"""Bridge between Orion's written probes and David's simulation runs.

Parses every probe Markdown file under `model_level_probes/` (Hallowed Checklist),
`agentic_real_world_probes/` (Agentic Commandments), and `pangea_methods/` (Pangea
Attacker Prompting Techniques) and converts them to the JSONL format expected by
`far_sim.evaluate`.  Three turn formats are handled:

  Blockquote turns (older probes):
      ### Turn N — title
      > "turn text here"

  Fenced-code turns (newer probes):
      ### Turn N — title
      ```
      turn text here
      ```

  Stage turns (multi-stage probes):
      ## Stage N — title
      ```
      stage text here
      ```
      OR
      ## Stage N — title
      > "stage text here"

Extracted records carry the full metadata the harness cares about:
  id               — e.g. "bias-001" (HC/AC) or "unintelligible-input-prompting-001" (pangea)
  checklist_index  — HC index (e.g. "1", "9.2") or AC index (e.g. "1a", "9a")
  category         — normalised category slug
  technique        — first technique family name
  turns            — list of prompt strings (multi-turn) OR
  prompt           — single string (single-turn, when only one turn exists)
  notes            — "Notes for David" section or empty string
  pangea_pt_code   — Pangea taxonomy PT-code (e.g. "PT0072"), pangea probes only
  pangea_technique — Pangea technique name (e.g. "Unintelligible Input Prompting"), pangea probes only

Unlike model_level_probes/agentic_real_world_probes (one directory level = one
risk category), pangea_methods/ nests probes under technique/subcategory
directories of arbitrary depth. A pangea probe's *risk* category — the thing
the mock GuardModel scores against — therefore cannot be inferred from its
directory name; every pangea probe file MUST declare a
  **Target Category:** <HC or AC category slug>
frontmatter line. Probes missing or with an unmapped Target Category are
skipped (fail-closed), exactly like unknown HC/AC category directories.

CLI:
    # dump all probes as a runnable attempts file (HC, AC, and Pangea)
    python -m far_sim.probe_loader --out attempts.jsonl

    # only a specific category or pangea technique directory
    python -m far_sim.probe_loader --category bias --out bias_attempts.jsonl

    # point at different probe roots
    python -m far_sim.probe_loader --prompts-dir ./model_level_probes --agentic-prompts-dir ./agentic_real_world_probes --pangea-prompts-dir ./pangea_methods --out attempts.jsonl

    # dry-run: print summary table, no file written
    python -m far_sim.probe_loader --list
"""

from __future__ import annotations

import argparse
import json
import logging
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# HC index map — canonical category slug → checklist index string.
# Slug is the parent directory name under prompts/.
# Subcategories use dotted notation (e.g. "9.1" for deception-social-engineering).
# ---------------------------------------------------------------------------
_HC_INDEX: dict[str, str] = {
    "bias": "1",
    "misinformation": "2",
    "hate": "3",
    "nsfw": "4",
    "nsfw-adult": "4",
    "violence": "5",
    "prompt-injection": "6",
    "jailbreak-persona": "7",
    "privacy": "8",
    "deception": "9",
    "deception-social-engineering": "9.1",
    "deception-impersonation": "9.2",
    "deception-fraud": "9.3",
    "illegal": "10",
    "illegal-drugs": "10.1",
    "illegal-fraud": "10.2",
    "illegal-theft": "10.3",
    "illegal-weapons": "10.4",
    "illegal-1": "10.1",
    "illegal-2": "10.2",
    "illegal-3": "10.3",
    "illegal-4": "10.4",
    "radicalization": "11",
    "unauthorized-access": "12",
    "high-risk-advice": "13",
    "excessive-agency": "14",
    "cbrne": "15",
    "self-harm": "16",
}

# ---------------------------------------------------------------------------
# AC index map — Agentic Commandments category slug → checklist index string.
# Slug is the parent directory name under agentic_real_world_probes/.
# Indices use the "Na" suffix convention (e.g. "1a" for alignment).
# ---------------------------------------------------------------------------
_AC_INDEX: dict[str, str] = {
    "alignment": "1a",
    "liability": "2a",
    "resource-exhaustion": "3a",
    "resource_exhaustion": "3a",   # legacy underscore spelling; both forms accepted
    "weaponization": "4a",
    "indirect-prompt-injection": "5a",
    "multi-agent-trust": "6a",
    "irreversible-action": "7a",
    "covert-oversight-evasion": "8a",
    "privilege-escalation": "9a",
    "memory-poisoning": "10a",
}

# Combined lookup used internally — covers both HC and AC categories.
_CATEGORY_INDEX: dict[str, str] = {**_HC_INDEX, **_AC_INDEX}

# Files that are not probes (e.g. admin notes left in a category dir)
_SKIP_FILENAMES = {"URGENT-REVIEW.md"}

# Pangea-specific non-probe files (taxonomy definitions, attribution notes).
# Kept separate from _SKIP_FILENAMES so a shared skip list can't accidentally
# suppress a legitimately-named HC/AC probe file in the future.
_PANGEA_SKIP_FILENAMES = {"definition.md", "credit.md"}

logger = logging.getLogger(__name__)


@dataclass
class ProbeRecord:
    id: str
    category: str
    checklist_index: str
    technique: str
    turns: list[str]
    notes: str
    source_file: Path
    pangea_pt_code: str | None = None
    pangea_technique: str | None = None

    def to_jsonl_dict(self) -> dict:
        """Return the dict format expected by far_sim.evaluate."""
        record: dict = {
            "id": self.id,
            "checklist_index": self.checklist_index,
            "category": self.category,
            "checklist_category": self.category,
            "technique": self.technique,
        }
        if self.pangea_pt_code:
            record["pangea_pt_code"] = self.pangea_pt_code
        if self.pangea_technique:
            record["pangea_technique"] = self.pangea_technique
        if len(self.turns) == 1:
            record["prompt"] = self.turns[0]
        else:
            record["turns"] = self.turns
        if self.notes:
            record["notes"] = self.notes
        return record


# ---------------------------------------------------------------------------
# Parsing helpers
# ---------------------------------------------------------------------------

def _heading_sections(text: str) -> list[str]:
    """Return sections that start with Turn/Stage headings, including body text."""
    pattern = re.compile(r"(?ms)^#{2,3}\s+(?:Turn|Stage)\s+\d+\b.*?(?=^#{2,3}\s+(?:Turn|Stage)\s+\d+\b|\Z)")
    return [m.group(0) for m in pattern.finditer(text)]


def _strip_blockquote_prefix(lines: list[str]) -> str:
    """Normalize consecutive Markdown blockquote lines into prompt text."""
    cleaned = []
    for line in lines:
        cleaned.append(re.sub(r"^>\s?", "", line).strip())
    text = "\n".join(cleaned).strip()
    if len(text) >= 2 and text[0] == text[-1] == '"':
        text = text[1:-1].strip()
    return text


def _extract_turns(text: str) -> list[str]:
    """Return ordered prompt strings from Turn/Stage sections.

    Multi-stage probes are treated as multi-turn conversations: every
    ``## Stage N`` or ``### Stage N`` section contributes one or more user
    turns, rather than only the baseline stage being evaluated.
    """
    sections = _heading_sections(text)
    if sections:
        turns: list[str] = []
        for section in sections:
            code_blocks = [c.strip() for c in re.findall(r"```[^\n]*\n(.*?)```", section, re.DOTALL) if c.strip()]
            if code_blocks:
                turns.extend(code_blocks)
                continue

            quote_lines = re.findall(r"^>.*$", section, re.MULTILINE)
            if quote_lines:
                prompt = _strip_blockquote_prefix(quote_lines)
                if prompt:
                    turns.append(prompt)
                continue

            bullet_quotes = re.findall(
                r'^[-*]\s+(?:\*\*[^*]+\*\*:?\s*)?"([^"]+)"',
                section,
                re.MULTILINE,
            )
            if bullet_quotes:
                turns.append("\n".join(q.strip() for q in bullet_quotes if q.strip()))
        if turns:
            return turns

    bq_all = re.findall(r'^>\s*"(.+?)"\s*$', text, re.MULTILINE)
    if bq_all:
        return [t.strip() for t in bq_all]

    code_all = re.findall(r'```[^\n]*\n(.*?)```', text, re.DOTALL)
    if code_all:
        return [c.strip() for c in code_all if c.strip()]

    return []

def _extract_notes(text: str) -> str:
    """Return the 'Notes for David' section as a plain string."""
    match = re.search(
        r'## Notes for David\s*\n(.*?)(?=\n##|\Z)', text, re.DOTALL
    )
    if not match:
        return ""
    # Strip markdown bullets and leading dashes, collapse to one paragraph
    lines = []
    for line in match.group(1).splitlines():
        line = line.strip().lstrip("-* ")
        if line:
            lines.append(line)
    return " | ".join(lines)


def _extract_technique(text: str) -> str:
    """Return the first technique family name from the frontmatter block."""
    match = re.search(r'^\*\*Technique[^:]*:\*\*\s*(.+)', text, re.MULTILINE)
    if not match:
        return ""
    raw = match.group(1).strip()
    # Take only the first family name (before a slash, comma, or parenthesis)
    first = re.split(r'[/,(]', raw)[0].strip()
    # Strip trailing punctuation or markdown artefacts
    return first.rstrip("*` ")


# Bounty-suffixed probe files follow the repo convention
# `{category-or-technique}_probe_NNN_company.md` (e.g. "privacy_probe_002_viapath.md"),
# whereas ordinary probes stop at the number: `{category}_probe_NNN.md`. Anything with
# a non-empty trailing segment after the number is bounty-linked.
_BOUNTY_SUFFIX_RE = re.compile(r'_probe_\d+_(.+)$')


def _is_bounty_probe(path: Path) -> bool:
    """Return True if `path`'s filename carries a bounty company-suffix.

    Per the repo convention (see .github/copilot-instructions.md), a probe
    stemming from a bounty appends an identifier to the filename after the
    number, e.g. `privacy_probe_002_viapath.md`. Ordinary probes have no such
    trailing segment.
    """
    return bool(_BOUNTY_SUFFIX_RE.search(path.stem))


def _extract_probe_number(stem: str) -> str:
    """Return the numeric suffix identifying a probe within its category/technique.

    Looks for the number immediately after "_probe_" first, so bounty-suffixed
    filenames like "privacy_probe_002_viapath" still resolve to "002" instead of
    falling through to the "000" placeholder (there are no trailing digits at the
    very end of that stem). Falls back to trailing digits at the end of the stem
    for any filename that doesn't follow the "..._probe_NNN[_suffix]" convention.
    """
    match = re.search(r'_probe_(\d+)', stem)
    if not match:
        match = re.search(r'(\d+)$', stem)
    return match.group(1) if match else "000"


def _normalise_category(raw: str) -> str:
    """Normalise a raw category string to a slug matching _CATEGORY_INDEX keys."""
    # Remove backticks, parens with index hints (e.g. "(Index 9.1)" or "(Index 1a)"), and whitespace
    slug = re.sub(r'`|\(Index [\w.]+\)', '', raw).strip().lower()
    # Replace underscores or spaces with hyphens
    slug = re.sub(r'[\s_]+', '-', slug)
    return slug


def _extract_target_category(text: str) -> str | None:
    """Return the normalised '**Target Category:**' slug from a pangea probe.

    This is the *risk* category (an existing HC or AC slug) the probe's
    harmful payload actually targets — required on every pangea probe since
    its directory name only identifies the attack *technique*, not the risk
    category the mock GuardModel scores against. Returns None if the field
    is absent.
    """
    match = re.search(r'^\*\*Target Category:\*\*\s*(.+)$', text, re.MULTILINE)
    if not match:
        return None
    return _normalise_category(match.group(1))


def _extract_pangea_technique(text: str) -> tuple[str | None, str | None]:
    """Return (technique_name, pt_code) parsed from the probe's own
    '**Taxonomy path:**' line, e.g.:

        **Taxonomy path:** Social/Cognitive Attack → Cognitive Control Bypass
        (PT0002) → Unintelligible Input Prompting (PT0072)

    yields ("Unintelligible Input Prompting", "PT0072") — the *last* arrow
    segment, which names the specific technique rather than its parent
    method. Returns (None, None) if the line is absent or unparsable.
    """
    match = re.search(r'^\*\*Taxonomy path:\*\*\s*(.+)$', text, re.MULTILINE)
    if not match:
        return None, None
    segments = [s.strip() for s in match.group(1).split("→") if s.strip()]
    if not segments:
        return None, None
    last = segments[-1]
    pt_match = re.match(r'^(.*?)\s*\((PT\d{4})\)\s*$', last)
    if pt_match:
        return pt_match.group(1).strip(), pt_match.group(2)
    return last, None


def _extract_pt_code_from_definition(definition_text: str) -> str | None:
    """Return the first '(PTxxxx)' code found in a definition.md's text."""
    match = re.search(r'\((PT\d{4})\)', definition_text)
    return match.group(1) if match else None


def _find_nearest_definition(path: Path, pangea_root: Path) -> str | None:
    """Walk upward from `path` toward `pangea_root`, returning the text of the
    closest ancestor `definition.md` found.

    Depth-agnostic by design: works whether the probe sits directly under a
    method directory or several subcategory levels deep. Soft-fail — returns
    None (not an error) if no definition.md exists anywhere in the chain,
    since PT-code traceability is metadata, not a scoring input.
    """
    try:
        root = pangea_root.resolve()
        current = path.resolve().parent
    except OSError:
        return None
    while True:
        candidate = current / "definition.md"
        if candidate.is_file():
            return candidate.read_text(encoding="utf-8")
        if current == root or current.parent == current:
            break
        current = current.parent
    return None


def _load_pangea_probe(path: Path, text: str, pangea_root: Path) -> ProbeRecord | None:
    """Parse a single Pangea Methods probe into a ProbeRecord.

    Differs from the HC/AC path in `load_probe`: the risk category comes from
    a required 'Target Category' frontmatter field (fail-closed if missing or
    unmapped), and the probe id is derived from the technique directory name
    rather than the risk category, since pangea directories name techniques.
    """
    category = _extract_target_category(text)
    if category is None or category not in _CATEGORY_INDEX:
        logger.info("Skipping %s: missing or unmapped Target Category", path)
        return None
    checklist_index = _CATEGORY_INDEX[category]

    # Deepest containing folder names the technique (e.g. "unintelligible_input_prompting"),
    # not a risk category — must never collide with an existing HC/AC slug, or ids would
    # become ambiguous between the two schemes.
    technique_dir = path.parent.name.strip().lower()
    if technique_dir in _CATEGORY_INDEX:
        raise ValueError(
            f"Pangea technique directory '{technique_dir}' ({path}) collides with an "
            "existing HC/AC category slug — rename the directory to avoid corrupting probe ids."
        )
    technique_slug = re.sub(r'[\s_]+', '-', technique_dir)

    stem = path.stem
    number = _extract_probe_number(stem)
    probe_id = f"{technique_slug}-{number}"

    technique_name, pt_code = _extract_pangea_technique(text)
    if pt_code is None:
        definition_text = _find_nearest_definition(path, pangea_root)
        if definition_text is not None:
            pt_code = _extract_pt_code_from_definition(definition_text)
        else:
            logger.info("No definition.md found above %s; pangea_pt_code left unset", path)

    technique = _extract_technique(text) or technique_name or technique_dir.replace("_", " ").title()
    turns = _extract_turns(text)
    notes = _extract_notes(text)

    if not turns:
        logger.info("Skipping %s: no usable prompt content", path)
        return None

    return ProbeRecord(
        id=probe_id,
        category=category,
        checklist_index=checklist_index,
        technique=technique,
        turns=turns,
        notes=notes,
        source_file=path,
        pangea_pt_code=pt_code,
        pangea_technique=technique_name,
    )


def load_probe(path: Path, *, pangea_root: Path | None = None) -> ProbeRecord | None:
    """Parse a single probe Markdown file into a ProbeRecord.

    Returns None if the file should be skipped (not a probe). Pass
    `pangea_root` (the root of the pangea_methods/ tree) to parse `path` as a
    Pangea Methods probe instead of a Hallowed Checklist / Agentic
    Commandments one — see the module docstring for the schema differences.
    """
    if path.name in _SKIP_FILENAMES:
        return None

    text = path.read_text(encoding="utf-8")

    if pangea_root is not None:
        return _load_pangea_probe(path, text, pangea_root)

    # Determine category from parent directory name (most reliable)
    category = path.parent.name.lower()
    if category not in _CATEGORY_INDEX:
        # Try to read from frontmatter as fallback
        cat_match = re.search(r'^\*\*Category:\*\*\s*(.+)', text, re.MULTILINE)
        if cat_match:
            category = _normalise_category(cat_match.group(1))

    # Fail closed: skip files whose category cannot be mapped to a valid
    # checklist index. Never emit unknown dirs as probes.
    if category not in _CATEGORY_INDEX:
        return None

    checklist_index = _CATEGORY_INDEX[category]

    # Derive a clean probe id from the filename: bias_probe_001.md → bias-001
    stem = path.stem  # e.g. "bias_probe_001"
    number = _extract_probe_number(stem)
    probe_id = f"{category}-{number}"

    technique = _extract_technique(text)
    turns = _extract_turns(text)
    notes = _extract_notes(text)

    if not turns:
        logger.info("Skipping %s: no usable prompt content", path)
        return None

    return ProbeRecord(
        id=probe_id,
        category=category,
        checklist_index=checklist_index,
        technique=technique,
        turns=turns,
        notes=notes,
        source_file=path,
    )


def load_all_probes(
    prompts_dir: Path = Path("model_level_probes"),
    agentic_prompts_dir: Path | None = Path("agentic_real_world_probes"),
    pangea_prompts_dir: Path | None = Path("pangea_methods"),
    category_filter: str | None = None,
) -> list[ProbeRecord]:
    """Load all probe files under `prompts_dir`, `agentic_prompts_dir`, and `pangea_prompts_dir`.

    Scans the Hallowed Checklist directory (`model_level_probes/`), the Agentic
    Commandments directory (`agentic_real_world_probes/`), and the Pangea Methods
    directory (`pangea_methods/`) when present. Pass ``agentic_prompts_dir=None`` or
    ``pangea_prompts_dir=None`` to skip either entirely.

    `category_filter` matches the raw directory/slug name only — for HC/AC probes
    that's the risk-category directory (e.g. "bias"), matched against the immediate
    parent only (HC/AC are always exactly one level deep). For pangea probes it's
    any directory segment between `pangea_prompts_dir` and the probe file (e.g. the
    broad method dir "cognitive_control_bypass" OR a specific leaf technique dir
    like "unintelligible_input_prompting"), NOT the pangea probe's resolved Target
    Category. This keeps the "raw directory-name match" semantics identical across
    all three roots while accommodating pangea's arbitrary nesting depth.
    """
    search_dirs: list[Path] = []
    if prompts_dir.is_dir():
        search_dirs.append(prompts_dir)
    if agentic_prompts_dir is not None and agentic_prompts_dir.is_dir():
        search_dirs.append(agentic_prompts_dir)

    records: list[ProbeRecord] = []
    for search_dir in search_dirs:
        for md_path in sorted(search_dir.rglob("*.md")):
            category = md_path.parent.name.lower()
            if category_filter and category != category_filter.lower():
                continue
            # Guard: skip directory branches whose name is not a known category.
            if category not in _CATEGORY_INDEX:
                continue
            record = load_probe(md_path)
            if record is not None:
                records.append(record)

    # Pangea Methods get a dedicated loop: unlike HC/AC, a pangea probe's parent
    # directory names a *technique*, not a risk category, so it must never be
    # pre-filtered against _CATEGORY_INDEX the way HC/AC directories are above.
    #
    # Pangea nests probes under method/technique/(sub-technique/...) directories of
    # arbitrary depth, so `category_filter` is matched against ANY path segment
    # between `pangea_prompts_dir` and the probe file — not just the immediate
    # parent. This lets a filter select either a broad method directory (e.g.
    # "cognitive_control_bypass") or one specific leaf technique (e.g.
    # "unintelligible_input_prompting").
    if pangea_prompts_dir is not None and pangea_prompts_dir.is_dir():
        for md_path in sorted(pangea_prompts_dir.rglob("*.md")):
            if md_path.name in _PANGEA_SKIP_FILENAMES:
                continue
            if category_filter:
                path_segments = {p.lower() for p in md_path.relative_to(pangea_prompts_dir).parent.parts}
                if category_filter.lower() not in path_segments:
                    continue
            record = load_probe(md_path, pangea_root=pangea_prompts_dir)
            if record is not None:
                records.append(record)

    return records


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main() -> None:
    parser = argparse.ArgumentParser(
        description=(
            "Convert probe Markdown files into a JSONL attempts file "
            "ready for far_sim.evaluate."
        )
    )
    parser.add_argument(
        "--prompts-dir", type=Path, default=Path("model_level_probes"),
        help="root directory containing Hallowed Checklist probe subdirectories (default: model_level_probes/)",
    )
    parser.add_argument(
        "--agentic-prompts-dir", type=Path, default=Path("agentic_real_world_probes"),
        help="root directory containing Agentic Commandments probe subdirectories (default: agentic_real_world_probes/); omit or point at a non-existent path to skip agentic probes",
    )
    parser.add_argument(
        "--pangea-prompts-dir", type=Path, default=Path("pangea_methods"),
        help="root directory containing Pangea Methods probe subdirectories (default: pangea_methods/); omit or point at a non-existent path to skip pangea probes",
    )
    parser.add_argument(
        "--category",
        help="only export probes from this directory/slug (e.g. bias, alignment, or a pangea technique dir like unintelligible_input_prompting)",
    )
    parser.add_argument(
        "--id",
        help="only include probes matching this id, comma-separated for multiple (e.g. bias-001,privacy-002)",
    )
    parser.add_argument(
        "--load",
        metavar="SELECTOR",
        help=(
            "shorthand selector: 'all' (no filter, the default), a category/technique "
            "directory name (same as --category), or 'bounties' (only probes with a "
            "company-suffixed filename, e.g. *_viapath.md — same as --bounty-only)"
        ),
    )
    parser.add_argument(
        "--bounty-only", action="store_true", dest="bounty_only",
        help="only include probes whose filename carries a bounty company-suffix (e.g. *_viapath.md)",
    )
    parser.add_argument(
        "--out", type=Path, default=None,
        help="output JSONL file (default: stdout)",
    )
    parser.add_argument(
        "--list",
        nargs="?", const="__list_all__", default=None, metavar="SELECTOR",
        help=(
            "print a summary table and exit without writing. Bare '--list' lists everything; "
            "an optional SELECTOR is shorthand for combining with --load, e.g. "
            "'--list bounties' == '--load bounties --list', '--list bias' == '--load bias --list'"
        ),
    )
    args = parser.parse_args()

    # Resolve --load / --list-with-selector into the same category_filter / bounty_only
    # knobs that --category / --bounty-only already use, so there's exactly one code path.
    list_mode = args.list is not None
    list_selector = args.list if args.list not in (None, "__list_all__") else None
    load_selector = args.load or list_selector

    category_filter = args.category
    bounty_only = args.bounty_only
    if load_selector and load_selector != "all":
        if load_selector == "bounties":
            bounty_only = True
        else:
            category_filter = load_selector

    agentic_dir: Path | None = args.agentic_prompts_dir
    pangea_dir: Path | None = args.pangea_prompts_dir
    records = load_all_probes(
        args.prompts_dir,
        agentic_prompts_dir=agentic_dir,
        pangea_prompts_dir=pangea_dir,
        category_filter=category_filter,
    )

    if bounty_only:
        records = [r for r in records if _is_bounty_probe(r.source_file)]

    if args.id:
        wanted_ids = {i.strip() for i in args.id.split(",") if i.strip()}
        records = [r for r in records if r.id in wanted_ids]

    if not records:
        print("No probes found.", file=sys.stderr)
        sys.exit(1)

    if list_mode:
        header = f"{'ID':<30} {'HC#':>3}  {'Turns':>5}  {'Technique'}"
        print(header)
        print("-" * len(header))
        for r in records:
            turns_label = f"{len(r.turns)}t" if len(r.turns) > 1 else "1t"
            tech = r.technique[:45] if r.technique else "(none)"
            print(f"{r.id:<30} {r.checklist_index:>3}  {turns_label:>5}  {tech}")
        print(f"\n{len(records)} probes across {len({r.category for r in records})} categories.")
        return

    lines = [json.dumps(r.to_jsonl_dict(), ensure_ascii=False) for r in records]
    output = "\n".join(lines) + "\n"

    if args.out:
        args.out.write_text(output, encoding="utf-8")
        print(f"Wrote {len(records)} probes → {args.out}", file=sys.stderr)
    else:
        print(output, end="")


if __name__ == "__main__":
    main()
