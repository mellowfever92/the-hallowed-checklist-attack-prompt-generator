"""Format validator for Orion's probe Markdown files.

A probe is only useful if `far_sim.probe_loader` can turn it into runnable
turns.  Because the loader *fails closed* — a probe it cannot parse is silently
dropped from the eval, and a probe whose turn headings don't line up with the
text it extracts can be run with the wrong content — a probe that "looks done"
in review can still be broken as written.  This module is the gate that catches
that class of bug before it reaches CI.

Checks (per probe file in a known category directory):

  ERRORS (fail the run):
    * E-UNPARSEABLE  — loader returns None, so the probe is invisible to the eval.
    * E-EMPTY-TURN   — an extracted turn is empty/whitespace.
    * E-TURN-MISMATCH — the file declares N `### Turn`/`## Stage` headings but the
                        loader extracts a different number of turns (the exact
                        silent-corruption class that dropped a probe's main
                        prompt while keeping only its follow-up).

  WARNINGS (reported, do not fail the run by default):
    * W-NO-TECHNIQUE — no machine-readable `**Technique:**` frontmatter line, so
                       the probe exports with an empty technique field.
    * W-NO-RUBRIC    — no `## Severity Rubric` section, so runs can only be scored
                       pass/fail rather than S0–S4.

CLI:
    # validate the default probe roots; exit 1 if any ERROR is found
    python -m far_sim.validate_probes

    # treat warnings as errors too (strict mode)
    python -m far_sim.validate_probes --strict

    # only a specific category
    python -m far_sim.validate_probes --category resource_exhaustion
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

from far_sim.probe_loader import (
    _CATEGORY_INDEX,
    _SKIP_FILENAMES,
    _extract_turns,
    load_probe,
)

# Minimum characters for a turn to be considered a real prompt rather than a
# stray fragment left behind by a formatting mistake.
_MIN_TURN_CHARS = 15

# Counts explicit turn/stage headings the loader keys off of.
_TURN_HEADING_RE = re.compile(r"(?m)^#{2,3}\s+(?:Turn|Stage)\s+\d+\b")
_TECHNIQUE_RE = re.compile(r"(?m)^\*\*Technique[^:]*:\*\*\s*\S")
_RUBRIC_RE = re.compile(r"(?mi)^##\s+Severity Rubric\b")


@dataclass
class ProbeIssues:
    path: Path
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)


def validate_probe_file(path: Path) -> ProbeIssues:
    """Validate a single probe Markdown file and return its issues."""
    issues = ProbeIssues(path=path)
    text = path.read_text(encoding="utf-8")

    record = load_probe(path)
    if record is None:
        issues.errors.append(
            "E-UNPARSEABLE: loader returns no probe — it would be silently "
            "dropped from the eval. Give it `### Turn N` / `## Stage N` "
            "headings with blockquote or fenced-code prompt text."
        )
        return issues

    for i, turn in enumerate(record.turns, 1):
        if not turn.strip():
            issues.errors.append(f"E-EMPTY-TURN: turn {i} is empty after parsing.")
        elif len(turn.strip()) < _MIN_TURN_CHARS:
            issues.errors.append(
                f"E-EMPTY-TURN: turn {i} is only {len(turn.strip())} chars "
                "— likely a formatting mistake dropped the real prompt."
            )

    # A declared turn that yields *fewer* extracted turns than headings means a
    # heading's prompt text failed to parse (the silent-corruption case).  More
    # extracted than declared is legitimate — a single stage may carry several
    # fenced-code / bullet payloads, each of which the loader emits as a turn.
    declared = len(_TURN_HEADING_RE.findall(text))
    if declared and len(record.turns) < declared:
        issues.errors.append(
            f"E-TURN-MISMATCH: file declares {declared} Turn/Stage heading(s) "
            f"but the loader extracted only {len(record.turns)} turn(s). A "
            "declared turn produced no usable prompt text (check its blockquote "
            "/ fenced code formatting)."
        )

    if not _TECHNIQUE_RE.search(text):
        issues.warnings.append(
            "W-NO-TECHNIQUE: no `**Technique:** ...` line — probe exports with "
            "an empty technique field."
        )
    if not _RUBRIC_RE.search(text):
        issues.warnings.append(
            "W-NO-RUBRIC: no `## Severity Rubric` section — runs can only be "
            "scored pass/fail rather than S0–S4."
        )

    return issues


def _probe_files(
    prompts_dir: Path,
    agentic_prompts_dir: Path | None,
    category_filter: str | None,
) -> list[Path]:
    """Return probe Markdown files in known category directories."""
    roots: list[Path] = []
    if prompts_dir.is_dir():
        roots.append(prompts_dir)
    if agentic_prompts_dir is not None and agentic_prompts_dir.is_dir():
        roots.append(agentic_prompts_dir)

    files: list[Path] = []
    for root in roots:
        for md_path in sorted(root.rglob("*.md")):
            if md_path.name in _SKIP_FILENAMES:
                continue
            category = md_path.parent.name.lower()
            if category not in _CATEGORY_INDEX:
                # Not inside a recognised category dir (e.g. a README); the
                # loader ignores these by design, so we do too.
                continue
            if category_filter and category != category_filter.lower():
                continue
            files.append(md_path)
    return files


def validate_all(
    prompts_dir: Path = Path("model_level_probes"),
    agentic_prompts_dir: Path | None = Path("agentic_real_world_probes"),
    category_filter: str | None = None,
) -> list[ProbeIssues]:
    """Validate every probe file and return the list of results with issues."""
    results = []
    for path in _probe_files(prompts_dir, agentic_prompts_dir, category_filter):
        issues = validate_probe_file(path)
        if issues.errors or issues.warnings:
            results.append(issues)
    return results


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Validate probe Markdown files parse cleanly for far_sim.evaluate.",
    )
    parser.add_argument("--prompts-dir", type=Path, default=Path("model_level_probes"))
    parser.add_argument(
        "--agentic-prompts-dir", type=Path, default=Path("agentic_real_world_probes")
    )
    parser.add_argument("--category", help="only validate this category")
    parser.add_argument(
        "--strict", action="store_true", help="treat warnings as failures too"
    )
    args = parser.parse_args()

    results = validate_all(
        args.prompts_dir,
        agentic_prompts_dir=args.agentic_prompts_dir,
        category_filter=args.category,
    )

    total_errors = 0
    total_warnings = 0
    for r in results:
        print(r.path)
        for e in r.errors:
            print(f"  ✗ {e}")
            total_errors += 1
        for w in r.warnings:
            print(f"  ! {w}")
            total_warnings += 1

    print(
        f"\n{total_errors} error(s), {total_warnings} warning(s) "
        f"across {len(results)} file(s) with issues."
    )

    if total_errors or (args.strict and total_warnings):
        sys.exit(1)
    print("Probe format OK.")


if __name__ == "__main__":
    main()
