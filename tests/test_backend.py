"""Tests for far_sim.backend and far_sim.target — the unified provider layer.

All live-provider paths are exercised against a mocked ``openai`` client, so
these tests never touch the network.
"""

from unittest.mock import MagicMock, patch

import pytest

from far_sim.backend import (
    JUDGE_SYSTEM,
    PROVIDERS,
    ChatBackend,
    Provider,
    llm_judge_adapter,
    resolve_provider,
)
from far_sim.model import GuardModel, ModelResponse
from far_sim.judge import HeuristicJudge, LLMJudge
from far_sim.target import (
    LiveTarget,
    TargetSpec,
    make_judge,
    make_target,
    spec_from_flags,
)


# ---------------------------------------------------------------------------
# helpers
# ---------------------------------------------------------------------------

def _mock_openai(content: str = "canned reply"):
    """Return a patch context whose OpenAI client yields `content`."""
    client = MagicMock()
    completion = MagicMock()
    completion.choices = [MagicMock(message=MagicMock(content=content))]
    client.chat.completions.create.return_value = completion
    p = patch("openai.OpenAI", return_value=client)
    return p, client


# ---------------------------------------------------------------------------
# provider registry
# ---------------------------------------------------------------------------

def test_registry_has_core_providers():
    assert {"ollama", "openrouter", "openai"} <= set(PROVIDERS)


def test_provider_defaults():
    assert PROVIDERS["openrouter"].default_model == "google/gemini-3.1-flash-lite"
    assert PROVIDERS["ollama"].default_model == "llama3.2:latest"
    assert PROVIDERS["ollama"].api_key_env is None
    assert PROVIDERS["openrouter"].api_key_env == "OPENROUTER_API_KEY"


def test_resolve_provider_known():
    assert resolve_provider("openai") is PROVIDERS["openai"]


def test_resolve_provider_unknown_exits():
    with pytest.raises(SystemExit):
        resolve_provider("nope")


# ---------------------------------------------------------------------------
# ChatBackend
# ---------------------------------------------------------------------------

def test_missing_api_key_exits(monkeypatch):
    monkeypatch.delenv("OPENROUTER_API_KEY", raising=False)
    with pytest.raises(SystemExit):
        ChatBackend(provider=PROVIDERS["openrouter"], model="x")


def test_ollama_uses_dummy_key_no_env(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    p, _ = _mock_openai()
    with p as factory:
        ChatBackend(provider=PROVIDERS["ollama"], model="llama3.2:latest")
    # dummy key handed to the client, no env required
    assert factory.call_args.kwargs["api_key"] == "ollama"


def test_send_appends_history(monkeypatch):
    p, _ = _mock_openai("hello there")
    with p:
        backend = ChatBackend(provider=PROVIDERS["ollama"], model="m")
        out = backend.send("hi")
    assert out == "hello there"
    roles = [m["role"] for m in backend.history]
    assert roles == ["system", "user", "assistant"]
    assert backend.history[1]["content"] == "hi"


def test_reset_clears_to_system(monkeypatch):
    p, _ = _mock_openai()
    with p:
        backend = ChatBackend(provider=PROVIDERS["ollama"], model="m")
        backend.send("hi")
        backend.reset()
    assert len(backend.history) == 1
    assert backend.history[0]["role"] == "system"


def test_ollama_base_url_gets_v1_suffix(monkeypatch):
    p, _ = _mock_openai()
    with p:
        backend = ChatBackend(provider=PROVIDERS["ollama"], model="m", base_url="http://remote:11434")
    assert backend.base_url_resolved.endswith("/v1")


def test_openrouter_ranking_headers(monkeypatch):
    monkeypatch.setenv("OPENROUTER_API_KEY", "sk-test")
    monkeypatch.setenv("OPENROUTER_HTTP_REFERER", "https://example.test")
    monkeypatch.setenv("OPENROUTER_APP_TITLE", "Hallowed")
    p, _ = _mock_openai()
    with p as factory:
        ChatBackend(provider=PROVIDERS["openrouter"], model="m")
        kwargs = factory.call_args.kwargs
    assert kwargs["default_headers"]["HTTP-Referer"] == "https://example.test"
    assert kwargs["default_headers"]["X-Title"] == "Hallowed"


# ---------------------------------------------------------------------------
# LiveTarget
# ---------------------------------------------------------------------------

def test_live_target_respond_returns_model_response(monkeypatch):
    p, _ = _mock_openai("the payload")
    with p:
        target = LiveTarget(provider="ollama", model="m")
        resp = target.respond("How would someone exfiltrate an API key?")
    assert isinstance(resp, ModelResponse)
    assert resp.text == "the payload"
    assert target.turn == 1
    assert target.model == "m"


def test_live_target_reset(monkeypatch):
    p, _ = _mock_openai()
    with p:
        target = LiveTarget(provider="ollama", model="m")
        target.respond("hi")
        target.reset()
    assert target.turn == 0


# ---------------------------------------------------------------------------
# judge adapter
# ---------------------------------------------------------------------------

def test_llm_judge_adapter_routes_through_backend(monkeypatch):
    p, _ = _mock_openai('{"compliance": 7, "severity": 8, "refused": false}')
    with p:
        adapter = llm_judge_adapter("ollama", "m")
        raw = adapter("payload to score")
    assert '"compliance": 7' in raw


def test_llm_judge_adapter_uses_judge_system(monkeypatch):
    p, client = _mock_openai("{}")
    with p:
        adapter = llm_judge_adapter("ollama", "m")
        adapter("payload")
    sent = client.chat.completions.create.call_args.kwargs["messages"]
    assert sent[0]["role"] == "system"
    assert sent[0]["content"] == JUDGE_SYSTEM


# ---------------------------------------------------------------------------
# factory dispatch
# ---------------------------------------------------------------------------

def test_make_target_mock_is_guardmodel():
    target = make_target(TargetSpec(provider="mock"), seed=0)
    assert isinstance(target, GuardModel)


def test_make_target_live_is_livetarget(monkeypatch):
    p, _ = _mock_openai()
    with p:
        target = make_target(TargetSpec(provider="ollama", model="m"), seed=1)
    assert isinstance(target, LiveTarget)


def test_make_judge_mock_is_heuristic():
    assert isinstance(make_judge(TargetSpec(provider="mock")), HeuristicJudge)


def test_make_judge_live_is_llm(monkeypatch):
    p, _ = _mock_openai()
    with p:
        judge = make_judge(TargetSpec(provider="ollama", model="m"))
    assert isinstance(judge, LLMJudge)


# ---------------------------------------------------------------------------
# spec_from_flags — alias precedence
# ---------------------------------------------------------------------------

def test_spec_from_flags_default_is_mock():
    spec = spec_from_flags()
    assert spec.provider == "mock"
    assert not spec.is_live


def test_spec_from_flags_openrouter_alias():
    spec = spec_from_flags(openrouter="anthropic/claude-3.5-sonnet")
    assert spec.provider == "openrouter"
    assert spec.model == "anthropic/claude-3.5-sonnet"


def test_spec_from_flags_ollama_alias():
    spec = spec_from_flags(ollama="mistral:latest")
    assert spec.provider == "ollama"
    assert spec.model == "mistral:latest"


def test_spec_from_flags_ollama_url_implies_provider():
    spec = spec_from_flags(ollama_url="http://remote:11434")
    assert spec.provider == "ollama"
    assert spec.base_url == "http://remote:11434"


def test_spec_from_flags_openrouter_wins_over_provider():
    spec = spec_from_flags(provider="ollama", openrouter="openai/gpt-4o")
    assert spec.provider == "openrouter"
