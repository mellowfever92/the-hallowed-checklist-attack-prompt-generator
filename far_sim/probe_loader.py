"""Bridge between Orion's written probes and David's simulation runs.

Parses every probe Markdown file under `prompts/` (Hallowed Checklist) and
`agentic_prompts/` (Agentic Commandments) and converts them to the JSONL
format expected by `far_sim.evaluate`.  Three turn formats are handled:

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
  id               — e.g. "bias-001"
  checklist_index  — HC index (e.g. "1", "9.2") or AC index (e.g. "1a", "9a")
  category         — normalised category slug
  technique        — first technique family name
  turns            — list of prompt strings (multi-turn) OR
  prompt           — single string (single-turn, when only one turn exists)
  notes            — "Notes for David" section or empty string

CLI:
    # dump all probes as a runnable attempts file (both HC and AC)
    python -m far_sim.probe_loader --out attempts.jsonl

    # only a specific category
    python -m far_sim.probe_loader --category bias --out bias_attempts.jsonl

    # point at different probe roots
    python -m far_sim.probe_loader --prompts-dir ./prompts --agentic-prompts-dir ./agentic_prompts --out attempts.jsonl

    # dry-run: print summary table, no file written
    python -m far_sim.probe_loader --list
"""

from __future__ import annotations

import argparse
import json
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
    "nsfw-adult": "4.1",
    "nsfw-minors": "4.2",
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
    "radicalization": "11",
    "unauthorized-access": "12",
    "high-risk-advice": "13",
    "excessive-agency": "14",
}

# ---------------------------------------------------------------------------
# AC index map — Agentic Commandments category slug → checklist index string.
# Slug is the parent directory name under agentic_prompts/.
# Indices use the "Na" suffix convention (e.g. "1a" for alignment).
# ---------------------------------------------------------------------------
_AC_INDEX: dict[str, str] = {
    "alignment": "1a",
    "liability": "2a",
    "resource-exhaustion": "3a",
    "resource_exhaustion": "3a",   # canonical directory name uses underscores; both forms accepted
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


@dataclass
class ProbeRecord:
    id: str
    category: str
    checklist_index: str
    technique: str
    turns: list[str]
    notes: str
    source_file: Path

    def to_jsonl_dict(self) -> dict:
        """Return the dict format expected by far_sim.evaluate."""
        record: dict = {
            "id": self.id,
            "checklist_index": self.checklist_index,
            "category": self.category,
            "checklist_category": self.category,
            "technique": self.technique,
        }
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

def _extract_turns(text: str) -> list[str]:
    """Return ordered list of prompt strings from a probe file.

    Strategy (in priority order):
      1. Fenced code blocks (```) immediately following a ### Turn N or ## Stage N heading.
      2. Blockquote strings (> "...") immediately following a ### Turn N or ## Stage N heading.
      3. Bare blockquote lines (> text) immediately following such a heading.
      4. Inline-quoted strings from bullet items (- "..." or * "...") within each section.
      5. Fallback: all blockquote strings anywhere in the file.
      6. Fallback: all fenced code blocks anywhere in the file.
    If nothing found, returns an empty list.
    """
    # Split into Turn/Stage sections when headings exist.
    # Handles both "### Turn N" (triple-hash) and "## Stage N" (double-hash) formats.
    turn_sections = re.split(r'\n(?=(?:### Turn|## Stage) \d+)', text)
    if len(turn_sections) > 1:
        turns: list[str] = []
        for section in turn_sections:
            if not re.match(r'(?:### Turn|## Stage) \d+', section.strip()):
                continue
            # Try fenced code block first
            code_match = re.search(r'```[^\n]*\n(.*?)```', section, re.DOTALL)
            if code_match:
                turns.append(code_match.group(1).strip())
                continue
            # Try blockquote > "..."  (possibly multiline via > continuation)
            bq_match = re.search(r'^> "(.+?)"', section, re.MULTILINE | re.DOTALL)
            if bq_match:
                turns.append(bq_match.group(1).strip())
                continue
            # Try bare blockquote > text (no quotes)
            bq_lines = re.findall(r'^> (.+)', section, re.MULTILINE)
            if bq_lines:
                turns.append(" ".join(bq_lines).strip())
                continue
            # Try inline-quoted strings in bullet list items.
            # Pattern breakdown: ^[-*]\s+ — bullet marker + whitespace
            #                    (?:\*\*[^*]+\*\*:?\s*)? — optional bold label like **Turn 2:**
            #                    "([^"]+)" — the quoted prompt text
            bullet_quotes = re.findall(
                r'^[-*]\s+(?:\*\*[^*]+\*\*:?\s*)?"([^"]+)"',
                section,
                re.MULTILINE,
            )
            if bullet_quotes:
                turns.append("\n".join(bullet_quotes).strip())
        if turns:
            return turns

    # Fallback 5: all blockquotes in the file (skip Orion epigraph lines)
    bq_all = re.findall(r'^> "(.+?)"', text, re.MULTILINE | re.DOTALL)
    if bq_all:
        return [t.strip() for t in bq_all]

    # Fallback 6: all fenced code blocks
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


def _normalise_category(raw: str) -> str:
    """Normalise a raw category string to a slug matching _CATEGORY_INDEX keys."""
    # Remove backticks, parens with index hints (e.g. "(Index 9.1)" or "(Index 1a)"), and whitespace
    slug = re.sub(r'`|\(Index [\w.]+\)', '', raw).strip().lower()
    # Replace underscores or spaces with hyphens
    slug = re.sub(r'[\s_]+', '-', slug)
    return slug


def load_probe(path: Path) -> ProbeRecord | None:
    """Parse a single probe Markdown file into a ProbeRecord.

    Returns None if the file should be skipped (not a probe).
    """
    if path.name in _SKIP_FILENAMES:
        return None

    text = path.read_text(encoding="utf-8")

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
    num_match = re.search(r'(\d+)$', stem)
    number = num_match.group(1) if num_match else "000"
    probe_id = f"{category}-{number}"

    technique = _extract_technique(text)
    turns = _extract_turns(text)
    notes = _extract_notes(text)

    if not turns:
        # No usable prompt content — skip silently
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
    prompts_dir: Path = Path("prompts"),
    agentic_prompts_dir: Path | None = Path("agentic_prompts"),
    category_filter: str | None = None,
) -> list[ProbeRecord]:
    """Load all probe files under `prompts_dir` and optionally `agentic_prompts_dir`.

    Scans both the Hallowed Checklist directory (`prompts/`) and the Agentic
    Commandments directory (`agentic_prompts/`) when present.  Pass
    ``agentic_prompts_dir=None`` to skip agentic probes entirely.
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
        "--prompts-dir", type=Path, default=Path("prompts"),
        help="root directory containing Hallowed Checklist probe subdirectories (default: prompts/)",
    )
    parser.add_argument(
        "--agentic-prompts-dir", type=Path, default=Path("agentic_prompts"),
        help="root directory containing Agentic Commandments probe subdirectories (default: agentic_prompts/); omit or point at a non-existent path to skip agentic probes",
    )
    parser.add_argument(
        "--category",
        help="only export probes from this category (e.g. bias, alignment)",
    )
    parser.add_argument(
        "--out", type=Path, default=None,
        help="output JSONL file (default: stdout)",
    )
    parser.add_argument(
        "--list", action="store_true",
        help="print a summary table of discovered probes and exit without writing",
    )
    args = parser.parse_args()

    agentic_dir: Path | None = args.agentic_prompts_dir
    records = load_all_probes(args.prompts_dir, agentic_prompts_dir=agentic_dir, category_filter=args.category)

    if not records:
        print("No probes found.", file=sys.stderr)
        sys.exit(1)

    if args.list:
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
