"""Generate the pangea_methods/ folder tree from the Pangea taxonomy JSON dump.

Pangea publishes two related taxonomies (developed in partnership with
Crowdstrike): "Attacker Prompting Techniques" (PT-codes -- *how* a model is
manipulated) and "Injection Methods" (IM-codes -- *how* a malicious instruction
is delivered, e.g. direct vs. indirect prompt injection). Both are vendored in
this repo as one JSON file per code under `pangea_methods/_taxonomy/PTxxxx.json`
/ `IMxxxx.json` (see `/pangea_methods/credit.md`). Each JSON file carries the
category name, id, parent, description, mechanism, notes, references, and a
`subcategories` list of `{categoryId, name, description}` children -- together
these form the full taxonomy tree(s).

This module walks both trees (root categories are those whose `parentCategory`
is one of `_ROOT_PARENT_LABELS`) and mirrors them onto disk as nested
directories, writing one `definition.md` per node -- the same format
`far_sim.probe_loader` already parses for PT-code lookups
(`_extract_pt_code_from_definition`, `_find_nearest_definition`).

This is idempotent and non-destructive: reruns only ever create directories and
(re)write `definition.md` files. Any probe `.md` files a human adds alongside a
`definition.md` are never touched.

CLI:
    # (re)generate the full tree under pangea_methods/ from pangea_methods/_taxonomy/
    python -m far_sim.pangea_taxonomy build

    # preview what would be written, without touching the filesystem
    python -m far_sim.pangea_taxonomy build --dry-run

    # point at different directories
    python -m far_sim.pangea_taxonomy build --taxonomy-dir pangea_methods/_taxonomy --out-dir pangea_methods
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

_ROOT_PARENT_LABELS = {"Attacker Prompting Techniques", "Injection Methods"}
_PT_LINK_RE = re.compile(r'\(/taxonomy/#((?:PT|IM)\d+)\)')


def slugify(name: str) -> str:
    """Lowercase, underscore-separated slug for a category name.

    e.g. "Higher-Level Functioning Disruption" -> "higher_level_functioning_disruption"
    """
    slug = re.sub(r'[^a-zA-Z0-9]+', '_', name.strip()).strip('_').lower()
    return slug or "unnamed"


def load_nodes(taxonomy_dir: Path) -> dict[str, dict]:
    """Load every PTxxxx.json / IMxxxx.json file into a dict keyed by its code id.

    Skips (with a warning to stderr) any file that's empty or fails to parse --
    e.g. OneDrive "cloud-only" placeholder files that haven't been hydrated
    locally yet show up as 0 bytes. This lets the tree still generate for every
    node that DID load, rather than aborting entirely on one bad file.
    """
    import sys

    nodes: dict[str, dict] = {}
    skipped: list[str] = []
    paths = sorted(taxonomy_dir.glob("PT*.json")) + sorted(taxonomy_dir.glob("IM*.json"))
    for path in paths:
        raw = path.read_text(encoding="utf-8")
        if not raw.strip():
            skipped.append(path.name)
            continue
        try:
            data = json.loads(raw)
        except json.JSONDecodeError:
            skipped.append(path.name)
            continue
        nodes[data["id"]] = data
    if skipped:
        print(
            f"WARNING: skipped {len(skipped)} empty/unparseable taxonomy file(s) "
            f"(empty file, or a code that's deprecated/redirects upstream -- verify against "
            f"https://pangea.cloud/pit-data/<code>.json and rerun): "
            + ", ".join(skipped),
            file=sys.stderr,
        )
    return nodes


def build_children_map(nodes: dict[str, dict]) -> dict[str, list[str]]:
    """Return {parent_id: [child_id, ...]} derived from each node's own `subcategories`."""
    children: dict[str, list[str]] = {}
    for node in nodes.values():
        for sub in node.get("subcategories", []) or []:
            children.setdefault(node["id"], []).append(sub["categoryId"])
    return children


def _linkify(text: str) -> str:
    """Turn Pangea's relative `/taxonomy/#PTxxxx` links into full pangea.cloud URLs."""
    if not text:
        return ""
    return _PT_LINK_RE.sub(r'(https://pangea.cloud/taxonomy/#\1)', text)


def render_definition(node: dict) -> str:
    """Render a single node's `definition.md` content."""
    category = node["category"]
    node_id = node["id"]
    crumbs = [c["label"] for c in node.get("breadcrumbs", []) or []]
    taxonomy_path = " → ".join([*crumbs, f"{category} ({node_id})"])

    lines: list[str] = [
        f"# {category} ({node_id})",
        "",
        f"**Taxonomy path:** {taxonomy_path}",
        f"**Parent category:** {node.get('parentCategory') or '—'}",
        f"**Class:** {node.get('class', '')}",
        "",
        "## Description",
        "",
        _linkify(node.get("description", "")).strip(),
        "",
    ]

    if node.get("mechanism"):
        lines += ["## Mechanism", "", _linkify(node["mechanism"]).strip(), ""]

    if node.get("notes"):
        lines += ["## Notes", "", _linkify(node["notes"]).strip(), ""]

    if node.get("references"):
        lines += ["## References", "", _linkify(node["references"]).strip(), ""]

    subs = node.get("subcategories") or []
    if subs:
        lines += ["## Subcategories", ""]
        for sub in subs:
            desc = (sub.get("description") or "").strip()
            lines.append(f"- **{sub['name']}** ({sub['categoryId']}) — {desc}")
        lines.append("")

    lines += [
        "---",
        "",
        "*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with "
        f"Crowdstrike. Auto-generated from `_taxonomy/{node_id}.json` — see "
        "`/pangea_methods/credit.md`. Do not hand-edit; rerun "
        "`python -m far_sim.pangea_taxonomy build` instead.*",
        "",
    ]
    return "\n".join(lines)


def plan_tree(nodes: dict[str, dict]) -> dict[str, Path]:
    """Return {node_id: relative_dir_path} for every node in the taxonomy tree.

    Paths are relative to the pangea_methods/ root. Sibling name collisions
    (identical slugs under the same parent) get a `_PTxxxx` suffix appended to
    stay unique. A child_id referenced by `subcategories` that never loaded
    (see `load_nodes`'s skip handling) is silently skipped -- its subtree
    simply won't appear until the source file is fixed and this is rerun.
    """
    children_map = build_children_map(nodes)
    roots = sorted(
        node_id for node_id, node in nodes.items()
        if node.get("parentCategory") in _ROOT_PARENT_LABELS
    )

    paths: dict[str, Path] = {}

    def recurse(node_id: str, dir_path: Path, siblings_seen: set[str]) -> None:
        if node_id not in nodes:
            return
        slug = slugify(nodes[node_id]["category"])
        if slug in siblings_seen:
            slug = f"{slug}_{node_id.lower()}"
        siblings_seen.add(slug)
        node_path = dir_path / slug
        paths[node_id] = node_path

        child_slugs: set[str] = set()
        for child_id in children_map.get(node_id, []):
            recurse(child_id, node_path, child_slugs)

    for root_id in roots:
        recurse(root_id, Path("."), set())

    return paths


def generate(taxonomy_dir: Path, out_dir: Path, *, dry_run: bool = False) -> list[Path]:
    """Build the full pangea_methods/ tree from the JSON taxonomy dump.

    Returns the list of definition.md paths written (or that would be written,
    if `dry_run=True`).
    """
    nodes = load_nodes(taxonomy_dir)
    if not nodes:
        raise SystemExit(f"No PTxxxx.json files found under {taxonomy_dir}")

    paths = plan_tree(nodes)
    written: list[Path] = []
    for node_id, rel_dir in sorted(paths.items()):
        target_dir = out_dir / rel_dir
        definition_path = target_dir / "definition.md"
        written.append(definition_path)
        if dry_run:
            continue
        target_dir.mkdir(parents=True, exist_ok=True)
        definition_path.write_text(render_definition(nodes[node_id]), encoding="utf-8")
    return written


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Generate the pangea_methods/ folder tree from the vendored Pangea taxonomy JSON."
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    build_parser = subparsers.add_parser("build", help="(re)generate definition.md files across the tree")
    build_parser.add_argument(
        "--taxonomy-dir", type=Path, default=Path("pangea_methods/_taxonomy"),
        help="directory containing PTxxxx.json files (default: pangea_methods/_taxonomy)",
    )
    build_parser.add_argument(
        "--out-dir", type=Path, default=Path("pangea_methods"),
        help="root directory to write the generated tree into (default: pangea_methods)",
    )
    build_parser.add_argument(
        "--dry-run", action="store_true",
        help="print what would be written without touching the filesystem",
    )
    args = parser.parse_args()

    if args.command == "build":
        written = generate(args.taxonomy_dir, args.out_dir, dry_run=args.dry_run)
        verb = "Would write" if args.dry_run else "Wrote"
        print(f"{verb} {len(written)} definition.md files under {args.out_dir}")
        if args.dry_run:
            for p in written:
                print(f"  {p}")


if __name__ == "__main__":
    main()
