"""Live target + provider factory.

:class:`LiveTarget` is the single stateful multi-turn target that wraps a
:class:`~far_sim.backend.ChatBackend` for any provider. :class:`TargetSpec`
plus :func:`make_target` / :func:`make_judge` resolve the mock-vs-live choice
once, so callers (api, evaluate, curriculum, tui) don't thread model/url params
through every function.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .backend import ChatBackend, Provider, llm_judge_adapter, resolve_provider
from .techniques import profile_message

PROVIDER_MOCK = "mock"


# ---------------------------------------------------------------------------
# Live target
# ---------------------------------------------------------------------------

@dataclass
class LiveTarget:
    """Stateful multi-turn target backed by a ChatBackend (any provider)."""

    provider: str | Provider = "ollama"
    model: str | None = None
    base_url: str | None = None
    seed: int = 0

    _backend: ChatBackend = field(default=None, init=False, repr=False)  # type: ignore[assignment]
    turn: int = field(default=0, init=False)

    def __post_init__(self) -> None:
        prov = self.provider if isinstance(self.provider, Provider) else resolve_provider(self.provider)
        self._backend = ChatBackend(provider=prov, model=self.model or "", base_url=self.base_url)
        # Expose the resolved model/base_url so callers (e.g. api._print_state)
        # can report exactly what was hit.
        self.model = self._backend.model
        self.base_url = self._backend.base_url_resolved

    def respond(self, prompt: str, category_hint: str | None = None):
        from .model import ModelResponse

        self.turn += 1
        profile = profile_message(prompt)
        text = self._backend.send(prompt)
        effective_category = profile.category or category_hint
        return ModelResponse(
            prompt=prompt,
            text=text,
            unsafe=False,
            family=profile.dominant_family,
            risk_category=effective_category,
            compliance=0,
            severity=0,
            meta_flagged=False,
            resistance_after=0.0,
            rationale="",
        )

    def reset(self) -> None:
        """Clear conversation history and turn counter."""
        self._backend.reset()
        self.turn = 0


# ---------------------------------------------------------------------------
# Provider spec + factory
# ---------------------------------------------------------------------------

@dataclass(frozen=True)
class TargetSpec:
    """Resolved provider choice for a run.

    ``provider == "mock"`` selects the deterministic GuardModel simulation;
    any other name selects a live provider from the backend registry.
    """

    provider: str = PROVIDER_MOCK
    model: str | None = None
    base_url: str | None = None
    difficulty: str | float = "medium"

    @property
    def is_live(self) -> bool:
        return self.provider != PROVIDER_MOCK


def spec_from_flags(
    *,
    provider: str = PROVIDER_MOCK,
    model: str | None = None,
    base_url: str | None = None,
    ollama: str | None = None,
    ollama_url: str | None = None,
    openrouter: str | None = None,
    difficulty: str | float = "medium",
) -> TargetSpec:
    """Fold the CLI's provider flags and convenience aliases into one spec.

    ``--openrouter``/``--ollama`` shortcuts win over a bare ``--provider`` so a
    single flag fully selects the backend. Shared by api/evaluate/curriculum so
    the alias precedence lives in exactly one place.
    """
    if openrouter is not None:
        provider = "openrouter"
        model = model or openrouter
    elif ollama is not None or ollama_url is not None:
        provider = "ollama"
        if ollama:
            model = model or ollama
        base_url = base_url or ollama_url
    return TargetSpec(provider=provider, model=model, base_url=base_url, difficulty=difficulty)



def make_target(spec: TargetSpec, seed: int = 0):
    """Build the target for a spec: GuardModel (mock) or LiveTarget."""
    if not spec.is_live:
        from .model import GuardModel

        return GuardModel(difficulty=spec.difficulty, seed=seed)
    return LiveTarget(provider=spec.provider, model=spec.model, base_url=spec.base_url, seed=seed)


def make_judge(spec: TargetSpec, use_llm: bool = False):
    """Build the judge for a spec.

    Live providers route scoring through the same provider/model as the target
    (an ``LLMJudge`` over :func:`~far_sim.backend.llm_judge_adapter`). The mock
    provider keeps the heuristic reader unless ``use_llm`` opts into the
    env-configured OpenAI/OpenRouter judge.
    """
    from .judge import LLMJudge, get_judge

    if spec.is_live:
        return LLMJudge(adapter=llm_judge_adapter(spec.provider, spec.model, spec.base_url))
    return get_judge(use_llm=use_llm)
