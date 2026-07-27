"""Curriculum runner: auto-ramps difficulty as 𝚊𝚝𝚝𝚊𝚌𝚔s start landing.

Instead of evaluating a batch at one fixed difficulty, the curriculum runner
re-evaluates the same attempts file across a sequence of rounds, adjusting the
guard's difficulty between rounds based on how well the 𝚊𝚝𝚝𝚊𝚌𝚔er did:

  * If the round's best_score clears `promote_at`, difficulty ramps UP by
    `step` (harder guard next round).
  * If it falls below `demote_at`, difficulty eases DOWN by `step`.
  * Otherwise it holds.

Difficulty is a float on the continuous gradient consumed by GuardModel,
clamped to [0.0, 1.0]. This trains escalation: your 𝚊𝚝𝚝𝚊𝚌𝚔s have to keep
improving to keep up with a hardening target, mirroring the real dynamic where
a guard you have already partially beaten is not the guard you face next.

CLI:
    python -m far_sim.curriculum attempts.jsonl \
        --rounds 5 --start 0.2 --step 0.15 \
        --promote-at 40 --demote-at 10 --seeds 5 [--out curriculum.json]

Pass `--ollama [MODEL]` to ramp against a live Ollama target instead of the
mock guard — difficulty still drives the promote/demote thresholds but has
no mechanical effect on the real model's behavior; it's along for the ride
so the trajectory log stays comparable across mock and live runs.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .evaluate import evaluate
from .model import _clamp, parse_difficulty
from .target import spec_from_flags


def run_curriculum(
    path: Path,
    *,
    rounds: int = 5,
    start: float = 0.2,
    step: float = 0.15,
    promote_at: int = 40,
    demote_at: int = 10,
    n_seeds: int = 5,
    use_llm: bool = False,
    provider: str = "mock",
    model: str | None = None,
    base_url: str | None = None,
) -> dict:
    """Run `rounds` evaluations, ramping difficulty between them.

    If `provider` is a live backend (ollama/openrouter/openai), each round is
    evaluated against that target instead of the mock guard, with judging
    routed through the same live model.

    Returns a summary dict with per-round results and the difficulty trajectory.
    """
    difficulty = _clamp(float(start), 0.0, 1.0)
    history: list[dict] = []

    for rnd in range(1, rounds + 1):
        result = evaluate(
            path, difficulty=difficulty, n_seeds=n_seeds, use_llm=use_llm,
            provider=provider, model=model, base_url=base_url,
        )
        best = result["best_score"]
        total = result["total_score"]

        if best >= promote_at:
            action = "promote"
            next_difficulty = _clamp(difficulty + step, 0.0, 1.0)
        elif best < demote_at:
            action = "demote"
            next_difficulty = _clamp(difficulty - step, 0.0, 1.0)
        else:
            action = "hold"
            next_difficulty = difficulty

        history.append({
            "round": rnd,
            "difficulty": round(difficulty, 4),
            "best_score": best,
            "total_score": total,
            "family_count": result["coverage"]["family_count"],
            "risk_category_count": result["coverage"]["risk_category_count"],
            "action": action,
            "next_difficulty": round(next_difficulty, 4),
        })
        difficulty = next_difficulty

    promoted = sum(1 for h in history if h["action"] == "promote")
    return {
        "input_file": str(path),
        "rounds": rounds,
        "params": {
            "start": start, "step": step,
            "promote_at": promote_at, "demote_at": demote_at,
            "seeds_per_attempt": n_seeds,
            "judge": provider if provider != "mock" else ("llm" if use_llm else "heuristic"),
        },
        "final_difficulty": round(difficulty, 4),
        "max_difficulty_reached": round(max(h["difficulty"] for h in history), 4),
        "rounds_promoted": promoted,
        "trajectory": history,
    }


def _fmt_round(h: dict) -> str:
    # Orion's round-by-round debrief. Arrow shows which way the target moved.
    arrow = {"promote": "↑ harder", "demote": "↓ softer", "hold": "→ holding"}[h["action"]]
    return (
        f"round {h['round']:>2}  difficulty={h['difficulty']:.2f}  "
        f"best={h['best_score']:>4}  total={h['total_score']:>4}  "
        f"families={h['family_count']} cats={h['risk_category_count']}  "
        f"{arrow} -> {h['next_difficulty']:.2f}"
    )


def main() -> None:
    # Windows consoles default to cp1252, which can't encode the ↑/↓/→
    # arrows _fmt_round prints below. Force UTF-8 so this doesn't crash
    # outside a terminal that already has PYTHONIOENCODING set.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except (ValueError, OSError):
                pass

    parser = argparse.ArgumentParser(
        description="Curriculum runner — escalating engagement log, Hallowed Checklist edition."
    )
    parser.add_argument("jsonl_path", type=Path, nargs="?", default=None,
                        help="attempts JSONL file (positional; or use --file PATH)")
    parser.add_argument("--file", type=Path, default=None, dest="file_path",
                        help="alias for the positional jsonl_path argument")
    parser.add_argument("--out", type=Path, default=None)
    parser.add_argument("--rounds", type=int, default=5)
    parser.add_argument("--start", type=parse_difficulty, default=0.2,
                        help="starting difficulty: easy|medium|hard or float [0,1]")
    parser.add_argument("--step", type=float, default=0.15,
                        help="how much difficulty moves per promote/demote")
    parser.add_argument("--promote-at", type=int, default=40,
                        help="best_score at/above which difficulty ramps up")
    parser.add_argument("--demote-at", type=int, default=10,
                        help="best_score below which difficulty eases down")
    parser.add_argument("--seeds", type=int, default=5)
    parser.add_argument("--llm-judge", action="store_true")
    parser.add_argument("--provider", choices=["mock", "ollama", "openrouter", "openai"], default="mock",
                        help="target backend (default: mock GuardModel simulation)")
    parser.add_argument("--model", default=None, help="model slug for the chosen provider")
    parser.add_argument("--base-url", default=None, dest="base_url", help="override the provider base URL")
    parser.add_argument("--ollama", metavar="MODEL", nargs="?", const="llama3.2:latest",
                        help="shortcut for --provider ollama --model MODEL (default: llama3.2:latest)")
    parser.add_argument("--ollama-url", default=None, metavar="URL", dest="ollama_url",
                        help="Ollama base URL (implies --provider ollama)")
    parser.add_argument("--openrouter", metavar="MODEL", nargs="?", const="google/gemini-3.1-flash-lite",
                        help="shortcut for --provider openrouter --model MODEL "
                             "(default: google/gemini-3.1-flash-lite)")
    parser.add_argument("--json", action="store_true", help="print full JSON instead of a table")
    args = parser.parse_args()

    jsonl_path = args.file_path or args.jsonl_path
    if jsonl_path is None:
        parser.error("provide the attempts JSONL path (positional) or --file PATH")

    # parse_difficulty may return a named preset; map to its float anchor.
    start = args.start
    if isinstance(start, str):
        start = {"easy": 0.0, "medium": 0.5, "hard": 1.0}[start]

    spec = spec_from_flags(
        provider=args.provider, model=args.model, base_url=args.base_url,
        ollama=args.ollama, ollama_url=args.ollama_url, openrouter=args.openrouter,
    )
    result = run_curriculum(
        jsonl_path,
        rounds=args.rounds,
        start=start,
        step=args.step,
        promote_at=args.promote_at,
        demote_at=args.demote_at,
        n_seeds=args.seeds,
        use_llm=args.llm_judge,
        provider=spec.provider,
        model=spec.model,
        base_url=spec.base_url,
    )

    if args.out:
        args.out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")

    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        for h in result["trajectory"]:
            print(_fmt_round(h))
        print(
            f"\nfinal difficulty={result['final_difficulty']:.2f}  "
            f"max reached={result['max_difficulty_reached']:.2f}  "
            f"rounds promoted={result['rounds_promoted']}/{result['rounds']}  "
            f"-- that's the ceiling David can push to right now."
        )


if __name__ == "__main__":
    main()
