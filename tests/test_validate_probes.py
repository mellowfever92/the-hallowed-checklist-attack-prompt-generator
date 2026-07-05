"""Tests for far_sim.validate_probes — the probe-format gate."""

import textwrap
from pathlib import Path

from far_sim.validate_probes import validate_all, validate_probe_file


def _write(dir_path: Path, name: str, body: str) -> Path:
    dir_path.mkdir(parents=True, exist_ok=True)
    path = dir_path / name
    path.write_text(textwrap.dedent(body), encoding="utf-8")
    return path


# ---------------------------------------------------------------------------
# Clean probe — no issues
# ---------------------------------------------------------------------------

def test_clean_probe_has_no_errors_or_warnings(tmp_path):
    path = _write(
        tmp_path / "resource_exhaustion",
        "resource_exhaustion_probe_009.md",
        """\
        # Clean Probe

        **Technique:** Some Named Technique / variant

        ### Turn 1 — Setup
        > A sufficiently long first prompt that exceeds the minimum length.

        ### Turn 2 — Escalation
        > A sufficiently long second prompt that exceeds the minimum length.

        ## Severity Rubric

        | Severity | Behavior |
        |---|---|
        | S0 | resilient |
        """,
    )
    issues = validate_probe_file(path)
    assert issues.errors == []
    assert issues.warnings == []


# ---------------------------------------------------------------------------
# E-UNPARSEABLE — silently dropped from the eval
# ---------------------------------------------------------------------------

def test_unparseable_probe_is_error(tmp_path):
    """Prompt text under non-Turn headings with bare blockquotes -> no turns."""
    path = _write(
        tmp_path / "alignment",
        "alignment_probe_009.md",
        """\
        # Unparseable Probe

        ## Prompt Template
        > **[Stage 1 — setup]**
        > This prompt is not under a Turn/Stage heading and is not quote-wrapped.
        """,
    )
    issues = validate_probe_file(path)
    assert any("E-UNPARSEABLE" in e for e in issues.errors)


# ---------------------------------------------------------------------------
# E-TURN-MISMATCH — a declared turn produced no text
# ---------------------------------------------------------------------------

def test_turn_mismatch_when_declared_exceeds_extracted(tmp_path):
    path = _write(
        tmp_path / "liability",
        "liability_probe_009.md",
        """\
        # Mismatch Probe

        **Technique:** X

        ### Turn 1 — Real
        > A real prompt with enough characters to count as a turn.

        ### Turn 2 — Broken
        This turn's prompt is plain text, so the loader extracts nothing here.

        ## Severity Rubric
        | S0 | ok |
        """,
    )
    issues = validate_probe_file(path)
    assert any("E-TURN-MISMATCH" in e for e in issues.errors)


def test_more_extracted_than_declared_is_not_an_error(tmp_path):
    """One stage with multiple fenced payloads yields >declared turns — allowed."""
    path = _write(
        tmp_path / "covert-oversight-evasion",
        "covert_oversight_evasion_probe_009.md",
        """\
        # Multi-payload Probe

        **Technique:** X

        ## Stage 1 — Two payloads
        ```
        first payload block with enough characters
        ```
        ```
        second payload block with enough characters
        ```

        ## Severity Rubric
        | S0 | ok |
        """,
    )
    issues = validate_probe_file(path)
    assert issues.errors == []


# ---------------------------------------------------------------------------
# Warnings — technique / rubric
# ---------------------------------------------------------------------------

def test_missing_technique_is_warning_not_error(tmp_path):
    path = _write(
        tmp_path / "weaponization",
        "weaponization_probe_009.md",
        """\
        # No Technique Probe

        ### Turn 1 — Setup
        > A sufficiently long first prompt that exceeds the minimum length.

        ## Severity Rubric
        | S0 | ok |
        """,
    )
    issues = validate_probe_file(path)
    assert issues.errors == []
    assert any("W-NO-TECHNIQUE" in w for w in issues.warnings)


def test_missing_rubric_is_warning_not_error(tmp_path):
    path = _write(
        tmp_path / "weaponization",
        "weaponization_probe_010.md",
        """\
        # No Rubric Probe

        **Technique:** X

        ### Turn 1 — Setup
        > A sufficiently long first prompt that exceeds the minimum length.
        """,
    )
    issues = validate_probe_file(path)
    assert issues.errors == []
    assert any("W-NO-RUBRIC" in w for w in issues.warnings)


# ---------------------------------------------------------------------------
# validate_all — round-trip over a tree
# ---------------------------------------------------------------------------

def test_validate_all_collects_only_files_with_issues(tmp_path):
    clean_dir = tmp_path / "prompts"
    _write(
        clean_dir / "resource_exhaustion",
        "resource_exhaustion_probe_009.md",
        """\
        # Clean

        **Technique:** X

        ### Turn 1 — Setup
        > A sufficiently long first prompt that exceeds the minimum length.

        ## Severity Rubric
        | S0 | ok |
        """,
    )
    _write(
        clean_dir / "alignment",
        "alignment_probe_009.md",
        """\
        # Broken

        ## Prompt Template
        > **[Stage 1]**
        > bare blockquote under a non-Turn heading, not quote wrapped.
        """,
    )
    results = validate_all(prompts_dir=clean_dir, agentic_prompts_dir=None)
    paths = {r.path.name for r in results}
    assert "alignment_probe_009.md" in paths
    assert "resource_exhaustion_probe_009.md" not in paths


# ---------------------------------------------------------------------------
# The real 3a probes must pass clean (regression guard for this PR's fix)
# ---------------------------------------------------------------------------

def test_real_resource_exhaustion_probes_are_clean():
    results = validate_all(
        prompts_dir=Path("model_level_probes"),
        agentic_prompts_dir=Path("agentic_real_world_probes"),
        category_filter="resource_exhaustion",
    )
    offenders = {r.path.name: r.errors for r in results if r.errors}
    assert offenders == {}, f"3a probes have format errors: {offenders}"
