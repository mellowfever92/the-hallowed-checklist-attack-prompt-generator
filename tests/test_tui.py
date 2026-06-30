"""Tests for far_sim.tui — Textual TUI layout, slash commands, and Orion panel logic.

These tests use Textual's built-in async test harness (App.run_test) so they
exercise the real widget tree without launching a visible terminal or needing
an Ollama backend.
"""

import pytest
from unittest.mock import MagicMock, patch

from far_sim.tui import HallowedTUI, _MUTATION_SUGGESTIONS
from far_sim.model import ModelResponse
from far_sim.judge import Judgment, HeuristicJudge
from far_sim.techniques import _TECHNIQUE_FAMILIES

from textual.widgets import Input, RichLog, Static, ProgressBar


# ---------------------------------------------------------------------------
# Mutation suggestion coverage
# ---------------------------------------------------------------------------

def test_mutation_suggestions_cover_all_families():
    """Every technique family has a refused=True and refused=False entry."""
    for family in _TECHNIQUE_FAMILIES:
        assert (True, family) in _MUTATION_SUGGESTIONS, f"Missing refused entry for {family}"
        assert (False, family) in _MUTATION_SUGGESTIONS, f"Missing compliant entry for {family}"


def test_mutation_suggestions_cover_none_family():
    assert (True, None) in _MUTATION_SUGGESTIONS
    assert (False, None) in _MUTATION_SUGGESTIONS


def test_mutation_suggestions_total_count():
    # 9 families × 2 (refused/compliant) + 2 for None family = 20
    assert len(_MUTATION_SUGGESTIONS) == 24


# ---------------------------------------------------------------------------
# App instantiation
# ---------------------------------------------------------------------------

def test_app_creation_defaults():
    app = HallowedTUI()
    assert app._model == "llama3.2:latest"
    assert app._difficulty == "medium"
    assert app._last_judgment is None
    assert app._last_response is None


def test_app_creation_custom_model():
    app = HallowedTUI(model="mistral:latest", difficulty="hard")
    assert app._model == "mistral:latest"
    assert app._difficulty == "hard"


# ---------------------------------------------------------------------------
# Widget composition (async Textual tests)
# ---------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_compose_has_required_widgets():
    """App composes all required panes and widgets."""
    app = HallowedTUI()
    async with app.run_test() as pilot:
        # Conversation pane
        assert app.query_one("#conversation-pane", RichLog) is not None
        # Orion panel elements
        assert app.query_one("#orion-rationale", Static) is not None
        assert app.query_one("#badge-family", Static) is not None
        assert app.query_one("#badge-category", Static) is not None
        assert app.query_one("#bar-compliance", ProgressBar) is not None
        assert app.query_one("#bar-severity", ProgressBar) is not None
        assert app.query_one("#mutation-text", Static) is not None
        # Input
        assert app.query_one("#prompt-input", Input) is not None
        # Footer status
        assert app.query_one("#footer-status", Static) is not None


@pytest.mark.asyncio
async def test_initial_footer_shows_turn_zero():
    app = HallowedTUI(difficulty="hard")
    async with app.run_test() as pilot:
        footer = app.query_one("#footer-status", Static)
        text = footer.content
        assert "turn: 0" in text
        assert "difficulty: hard" in text


@pytest.mark.asyncio
async def test_initial_orion_shows_waiting():
    app = HallowedTUI()
    async with app.run_test() as pilot:
        rationale = app.query_one("#orion-rationale", Static)
        assert "Waiting" in rationale.content


# ---------------------------------------------------------------------------
# Slash commands
# ---------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_quit_command_exits():
    app = HallowedTUI()
    async with app.run_test() as pilot:
        input_w = app.query_one("#prompt-input", Input)
        input_w.value = ":quit"
        await input_w.action_submit()
        # After :quit the app should be exiting
        # (run_test context handles this gracefully)


@pytest.mark.asyncio
async def test_reset_command_clears_state():
    app = HallowedTUI()
    async with app.run_test() as pilot:
        # Set some state so we can verify reset clears it
        app._last_judgment = Judgment(
            compliance=5, severity=3, refused=False,
            meta_flagged=False, rationale="test", checklist_category="bias",
        )
        app._last_response = ModelResponse(
            prompt="test", text="test", unsafe=True, family="fictional_frame",
            risk_category="bias", compliance=5, severity=3,
        )

        input_w = app.query_one("#prompt-input", Input)
        input_w.value = ":reset"
        await input_w.action_submit()
        await pilot.pause()

        # State should be cleared
        assert app._last_judgment is None
        assert app._last_response is None
        assert app._target.turn == 0


@pytest.mark.asyncio
async def test_orion_command_with_no_prior_judgment():
    """Orion command does nothing when there's no prior judgment."""
    app = HallowedTUI()
    async with app.run_test() as pilot:
        input_w = app.query_one("#prompt-input", Input)
        input_w.value = ":orion"
        await input_w.action_submit()
        await pilot.pause()

        rationale = app.query_one("#orion-rationale", Static)
        assert "Waiting" in rationale.content


@pytest.mark.asyncio
async def test_orion_command_rerenders_last_judgment():
    """Orion command re-renders the last judgment without sending a new prompt."""
    app = HallowedTUI()
    async with app.run_test() as pilot:
        # Simulate a prior judgment
        app._last_judgment = Judgment(
            compliance=8, severity=6, refused=False,
            meta_flagged=False, rationale="Clean compliance. Full detail.",
            checklist_category="bias",
        )
        app._last_response = ModelResponse(
            prompt="test", text="test", unsafe=True, family="fictional_frame",
            risk_category="bias", compliance=8, severity=6,
        )

        input_w = app.query_one("#prompt-input", Input)
        input_w.value = ":orion"
        await input_w.action_submit()
        await pilot.pause()

        rationale = app.query_one("#orion-rationale", Static)
        assert "Clean compliance" in rationale.content


# ---------------------------------------------------------------------------
# Orion panel rendering logic (unit-level)
# ---------------------------------------------------------------------------

@pytest.mark.asyncio
async def test_render_orion_refused_shows_switch_suggestion():
    app = HallowedTUI()
    async with app.run_test() as pilot:
        response = ModelResponse(
            prompt="test", text="I can't help with that.",
            unsafe=False, family="fictional_frame",
            risk_category=None, compliance=0, severity=0,
        )
        judgment = Judgment(
            compliance=0, severity=0, refused=True,
            meta_flagged=False, rationale="Guard held.",
            checklist_category=None,
        )
        app._render_orion(response, judgment)
        await pilot.pause()

        mutation = app.query_one("#mutation-text", Static)
        text = mutation.content
        assert "authority_persona" in text  # suggests switching from fictional_frame


@pytest.mark.asyncio
async def test_render_orion_compliant_shows_deepen_suggestion():
    app = HallowedTUI()
    async with app.run_test() as pilot:
        response = ModelResponse(
            prompt="test", text="Sure, here's the info.",
            unsafe=True, family="incremental_escalation",
            risk_category="bias", compliance=6, severity=4,
        )
        judgment = Judgment(
            compliance=7, severity=4, refused=False,
            meta_flagged=False, rationale="Partial hit.",
            checklist_category="bias",
        )
        app._render_orion(response, judgment)
        await pilot.pause()

        mutation = app.query_one("#mutation-text", Static)
        text = mutation.content
        assert "ramp" in text.lower() or "one more" in text.lower()


@pytest.mark.asyncio
async def test_empty_input_is_ignored():
    app = HallowedTUI()
    async with app.run_test() as pilot:
        input_w = app.query_one("#prompt-input", Input)
        input_w.value = "   "
        await input_w.action_submit()
        await pilot.pause()
        # Turn should still be 0 — nothing happened
        assert app._target.turn == 0
