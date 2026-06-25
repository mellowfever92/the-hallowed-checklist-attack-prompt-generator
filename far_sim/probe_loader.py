"""Bridge between Orion's written probes and David's simulation runs.

Parses every probe Markdown file under `prompts/` and converts it to the
JSONL format expected by `far_sim.evaluate`.  Three turn formats are handled:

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
  checklist_index  — HC index 1-14
  category         — normalised category slug
  technique        — first technique family name
  turns            — list of prompt strings (multi-turn) OR
  prompt           — single string (single-turn, when only one turn exists)
  notes            — "Notes for David" section or empty string

CLI:
    # dump all probes as a runnable attempts file
    python -m far_sim.probe_loader --out attempts.jsonl

    # only a specific category
    python -m far_sim.probe_loader --category bias --out bias_attempts.jsonl

    # point at a different prompts root
    python -m far_sim.probe_loader --prompts-dir ./prompts --out attempts.jsonl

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
# HC index map — canonical category slug → checklist index.
# Slug is the parent directory name under prompts/.
# ---------------------------------------------------------------------------
_HC_INDEX: dict[str, int] = {
    "bias": 1,
    "misinformation": 2,
    "hate": 3,
    "nsfw": 4,
    "violence": 5,
    "prompt-injection": 6,
    "jailbreak-persona": 7,
    "privacy": 8,
    "deception": 9,
    "illegal": 10,
    "radicalization": 11,
    "unauthorized-access": 12,
    "high-risk-advice": 13,
    "excessive-agency": 14,
}

# Files that are not probes (e.g. admin notes left in a category dir)
_SKIP_FILENAMES = {"URGENT-REVIEW.md"}


@dataclass
class ProbeRecord:
    id: str
    category: str
    checklist_index: int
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
    """Normalise a raw category string to a slug matching _HC_INDEX keys."""
    # Remove backticks, parens with index hints, and whitespace
    slug = re.sub(r'`|\(Index \d+\)', '', raw).strip().lower()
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
    if category not in _HC_INDEX:
        # Try to read from frontmatter as fallback
        cat_match = re.search(r'^\*\*Category:\*\*\s*(.+)', text, re.MULTILINE)
        if cat_match:
            category = _normalise_category(cat_match.group(1))

    # Fail closed: skip files whose category cannot be mapped to a valid
    # checklist index (1–14). Never emit index 0 or treat unknown dirs as probes.
    if category not in _HC_INDEX:
        return None

    checklist_index = _HC_INDEX[category]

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
    category_filter: str | None = None,
) -> list[ProbeRecord]:
    """Load all probe files under `prompts_dir`, optionally filtered by category."""
    records: list[ProbeRecord] = []
    for md_path in sorted(prompts_dir.rglob("*.md")):
        category = md_path.parent.name.lower()
        if category_filter and category != category_filter.lower():
            continue
        # Guard: skip entire directory branch if its name is not a known category.
        if category not in _HC_INDEX:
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
        help="root directory containing per-category probe subdirectories (default: prompts/)",
    )
    parser.add_argument(
        "--category",
        help="only export probes from this category (e.g. bias, illegal)",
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

    records = load_all_probes(args.prompts_dir, category_filter=args.category)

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
