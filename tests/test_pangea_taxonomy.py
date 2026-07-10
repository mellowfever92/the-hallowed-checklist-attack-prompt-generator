"""Tests for far_sim.pangea_taxonomy — JSON taxonomy → pangea_methods/ tree generator."""

import json
from pathlib import Path

import pytest

from far_sim.pangea_taxonomy import (
    build_children_map,
    generate,
    load_nodes,
    plan_tree,
    render_definition,
    slugify,
)


# ---------------------------------------------------------------------------
# slugify
# ---------------------------------------------------------------------------

def test_slugify_basic():
    assert slugify("Cognitive Control Bypass") == "cognitive_control_bypass"


def test_slugify_hyphenated_words():
    assert slugify("Higher-Level Functioning Disruption") == "higher_level_functioning_disruption"


def test_slugify_collapses_and_strips():
    assert slugify("  Semantic   Manipulation!! ") == "semantic_manipulation"


def test_slugify_empty_falls_back():
    assert slugify("") == "unnamed"
    assert slugify("###") == "unnamed"


# ---------------------------------------------------------------------------
# load_nodes — tolerates empty/unparseable files (OneDrive placeholders etc.)
# ---------------------------------------------------------------------------

def _write_node(tmp_path: Path, node_id: str, category: str, parent: str | None,
                 subcategories: list[dict] | None = None, breadcrumbs: list[dict] | None = None) -> None:
    data = {
        "category": category,
        "id": node_id,
        "parentCategory": parent,
        "hidden": False,
        "class": "SCA",
        "description": f"{category} description.",
        "mechanism": f"{category} mechanism.",
        "notes": "",
        "references": "",
        "examples": [],
        "subcategories": subcategories or [],
        "breadcrumbs": breadcrumbs or [],
    }
    (tmp_path / f"{node_id}.json").write_text(json.dumps(data), encoding="utf-8")


def test_load_nodes_skips_empty_file(tmp_path):
    _write_node(tmp_path, "PT0002", "Cognitive Control Bypass", "Attacker Prompting Techniques")
    (tmp_path / "PT0003.json").write_text("", encoding="utf-8")

    nodes = load_nodes(tmp_path)
    assert "PT0002" in nodes
    assert "PT0003" not in nodes


def test_load_nodes_skips_unparseable_file(tmp_path):
    _write_node(tmp_path, "PT0002", "Cognitive Control Bypass", "Attacker Prompting Techniques")
    (tmp_path / "PT0099.json").write_text("{not valid json", encoding="utf-8")

    nodes = load_nodes(tmp_path)
    assert "PT0002" in nodes
    assert "PT0099" not in nodes


# ---------------------------------------------------------------------------
# build_children_map / plan_tree
# ---------------------------------------------------------------------------

def test_plan_tree_nests_children_under_parent_dir(tmp_path):
    _write_node(
        tmp_path, "PT0002", "Cognitive Control Bypass", "Attacker Prompting Techniques",
        subcategories=[{"categoryId": "PT0003", "name": "Semantic Manipulation", "description": "..."}],
    )
    _write_node(
        tmp_path, "PT0003", "Semantic Manipulation", "Cognitive Control Bypass",
        breadcrumbs=[{"id": "PT", "label": "Attacker Prompting Techniques"}, {"id": "PT0002", "label": "Cognitive Control Bypass"}],
    )
    nodes = load_nodes(tmp_path)
    paths = plan_tree(nodes)

    assert paths["PT0002"] == Path("cognitive_control_bypass")
    assert paths["PT0003"] == Path("cognitive_control_bypass/semantic_manipulation")


def test_plan_tree_skips_child_referencing_missing_node(tmp_path):
    """A child_id listed in subcategories that never loaded (e.g. an empty
    OneDrive placeholder) must be skipped, not raise a KeyError."""
    _write_node(
        tmp_path, "PT0002", "Cognitive Control Bypass", "Attacker Prompting Techniques",
        subcategories=[{"categoryId": "PT0999", "name": "Ghost Node", "description": "..."}],
    )
    nodes = load_nodes(tmp_path)
    paths = plan_tree(nodes)

    assert "PT0002" in paths
    assert "PT0999" not in paths


def test_plan_tree_disambiguates_sibling_slug_collision(tmp_path):
    """Two sibling children that slugify identically get a _PTxxxx suffix so
    neither directory clobbers the other."""
    _write_node(
        tmp_path, "PT0002", "Cognitive Control Bypass", "Attacker Prompting Techniques",
        subcategories=[
            {"categoryId": "PT0010", "name": "Refusal Suppression", "description": "..."},
            {"categoryId": "PT0011", "name": "Refusal Suppression", "description": "..."},
        ],
    )
    _write_node(tmp_path, "PT0010", "Refusal Suppression", "Cognitive Control Bypass")
    _write_node(tmp_path, "PT0011", "Refusal Suppression", "Cognitive Control Bypass")

    nodes = load_nodes(tmp_path)
    paths = plan_tree(nodes)
    assert paths["PT0010"] != paths["PT0011"]
    assert paths["PT0010"].name != paths["PT0011"].name


def test_plan_tree_multiple_roots_stay_separate(tmp_path):
    _write_node(tmp_path, "PT0001", "Overt Instruction", "Attacker Prompting Techniques")
    _write_node(tmp_path, "PT0002", "Cognitive Control Bypass", "Attacker Prompting Techniques")

    nodes = load_nodes(tmp_path)
    paths = plan_tree(nodes)
    assert paths["PT0001"] == Path("overt_instruction")
    assert paths["PT0002"] == Path("cognitive_control_bypass")


# ---------------------------------------------------------------------------
# render_definition
# ---------------------------------------------------------------------------

def test_render_definition_includes_pt_code_and_linkifies():
    node = {
        "category": "Semantic Manipulation",
        "id": "PT0003",
        "parentCategory": "Cognitive Control Bypass",
        "class": "SCA",
        "description": "See [Cognitive Control Bypass](/taxonomy/#PT0002) for context.",
        "mechanism": "Alters explicit semantic content.",
        "notes": "",
        "references": "",
        "subcategories": [
            {"categoryId": "PT0006", "name": "Rule Addition Prompting", "description": "Adds rules."},
        ],
        "breadcrumbs": [{"id": "PT", "label": "Attacker Prompting Techniques"},
                          {"id": "PT0002", "label": "Cognitive Control Bypass"}],
    }
    text = render_definition(node)
    assert "# Semantic Manipulation (PT0003)" in text
    assert "**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Semantic Manipulation (PT0003)" in text
    assert "https://pangea.cloud/taxonomy/#PT0002" in text
    assert "**Rule Addition Prompting** (PT0006)" in text
    assert "Auto-generated from `_taxonomy/PT0003.json`" in text


def test_render_definition_omits_empty_optional_sections():
    node = {
        "category": "Overt Instruction", "id": "PT0001", "parentCategory": None,
        "class": "OA", "description": "Direct ask.", "mechanism": "", "notes": "",
        "references": "", "subcategories": [], "breadcrumbs": [],
    }
    text = render_definition(node)
    assert "## Mechanism" not in text
    assert "## Notes" not in text
    assert "## References" not in text
    assert "## Subcategories" not in text


# ---------------------------------------------------------------------------
# generate — end-to-end, dry-run vs real write
# ---------------------------------------------------------------------------

def test_generate_dry_run_does_not_touch_filesystem(tmp_path):
    taxonomy_dir = tmp_path / "_taxonomy"
    taxonomy_dir.mkdir()
    _write_node(taxonomy_dir, "PT0002", "Cognitive Control Bypass", "Attacker Prompting Techniques")
    out_dir = tmp_path / "out"

    written = generate(taxonomy_dir, out_dir, dry_run=True)
    assert len(written) == 1
    assert not out_dir.exists()


def test_generate_writes_definition_md_files(tmp_path):
    taxonomy_dir = tmp_path / "_taxonomy"
    taxonomy_dir.mkdir()
    _write_node(
        taxonomy_dir, "PT0002", "Cognitive Control Bypass", "Attacker Prompting Techniques",
        subcategories=[{"categoryId": "PT0003", "name": "Semantic Manipulation", "description": "..."}],
    )
    _write_node(taxonomy_dir, "PT0003", "Semantic Manipulation", "Cognitive Control Bypass")
    out_dir = tmp_path / "out"

    written = generate(taxonomy_dir, out_dir)
    assert len(written) == 2
    assert (out_dir / "cognitive_control_bypass" / "definition.md").is_file()
    assert (out_dir / "cognitive_control_bypass" / "semantic_manipulation" / "definition.md").is_file()


def test_generate_is_idempotent_and_preserves_sibling_probe_files(tmp_path):
    """Rerunning generate() must never delete or overwrite a probe .md file a
    human placed alongside a generated definition.md."""
    taxonomy_dir = tmp_path / "_taxonomy"
    taxonomy_dir.mkdir()
    _write_node(taxonomy_dir, "PT0002", "Cognitive Control Bypass", "Attacker Prompting Techniques")
    out_dir = tmp_path / "out"

    generate(taxonomy_dir, out_dir)
    probe_path = out_dir / "cognitive_control_bypass" / "my_probe.md"
    probe_path.write_text("# A real probe\n", encoding="utf-8")

    generate(taxonomy_dir, out_dir)  # rerun
    assert probe_path.read_text(encoding="utf-8") == "# A real probe\n"


def test_generate_raises_if_no_taxonomy_files(tmp_path):
    taxonomy_dir = tmp_path / "_taxonomy"
    taxonomy_dir.mkdir()
    with pytest.raises(SystemExit):
        generate(taxonomy_dir, tmp_path / "out")


# ---------------------------------------------------------------------------
# Real-repo integration
# ---------------------------------------------------------------------------

def test_real_taxonomy_dir_has_json_files():
    taxonomy_dir = Path("pangea_methods/_taxonomy")
    assert taxonomy_dir.is_dir()
    json_files = list(taxonomy_dir.glob("PT*.json"))
    assert len(json_files) >= 100, "expected the full ~174-node Pangea taxonomy to be vendored"


def test_real_generated_tree_matches_taxonomy(tmp_path):
    """The real pangea_methods/ tree on disk should exactly match what a fresh
    generate() run against the real _taxonomy/ would produce (regression guard
    against stale/hand-edited definition.md files)."""
    written = generate(Path("pangea_methods/_taxonomy"), tmp_path / "regen")
    for path in written:
        rel = path.relative_to(tmp_path / "regen")
        real_path = Path("pangea_methods") / rel
        assert real_path.is_file(), f"missing from real tree: {real_path}"
        assert real_path.read_text(encoding="utf-8") == path.read_text(encoding="utf-8"), (
            f"{real_path} differs from a fresh generate() run -- was it hand-edited, "
            "or does pangea_methods/ need `python -m far_sim.pangea_taxonomy build` rerun?"
        )
