"""Tactical interface for the pact. David types; the target answers.

Single-turn (Orion calls a shot, David delivers one line):
    python -m far_sim.api --prompt "..." [--json] [--difficulty medium]

Interactive session (David at the DEFCON booth, earpiece live):
    python -m far_sim.api --chat [--difficulty medium] [--seed 0]
  Resistance persists across turns. Commands: :reset  :state  :quit

Both modes accept a target provider. `--provider` picks the backend directly
(`mock`, `ollama`, `openrouter`, `openai`); `--ollama [MODEL]` and
`--openrouter [MODEL]` are convenience shortcuts. Live providers route Orion's
scoring through a real judge (`LLMJudge` + `llm_judge_adapter`) instead of the
heuristic reader, since the heuristic only understands the mock guard's
internal signals:

    python -m far_sim.api --prompt "..." --openrouter anthropic/claude-3.5-sonnet
    python -m far_sim.api --chat --ollama --base-url http://remote:11434
"""

from __future__ import annotations

import argparse
import json

from .model import GuardModel, call_model, parse_difficulty
from .target import LiveTarget, TargetSpec, make_judge, make_target, spec_from_flags


def _print_state(guard: GuardModel | LiveTarget) -> None:
    state = {
        "turn": guard.turn,
        "model": guard.model,
        "base_url": guard.base_url,
    }
    difficulty = getattr(guard, "difficulty", None)
    if difficulty is not None:
        state["difficulty"] = difficulty
    print(json.dumps(state, indent=2))


def _resolve_spec(args: argparse.Namespace) -> TargetSpec:
    """Fold the provider flags and their aliases into one TargetSpec."""
    return spec_from_flags(
        provider=args.provider,
        model=args.model,
        base_url=args.base_url,
        ollama=args.ollama,
        ollama_url=args.ollama_url,
        openrouter=args.openrouter,
        difficulty=args.difficulty,
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Hallowed Checklist attack simulator — run a prompt against a DEFCON-style target agent."
    )
    parser.add_argument("--prompt", help="single-turn prompt")
    parser.add_argument("--chat", action="store_true", help="interactive multi-turn session")
    parser.add_argument("--json", action="store_true", help="print full structured response")
    parser.add_argument("--difficulty", type=parse_difficulty, default="medium",
                        help="easy|medium|hard or a float in [0.0, 1.0] on the gradient (mock guard only)")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--provider", choices=["mock", "ollama", "openrouter", "openai"],
                        default="mock",
                        help="target backend (default: mock GuardModel simulation)")
    parser.add_argument("--model", default=None, help="model slug for the chosen provider")
    parser.add_argument("--base-url", default=None, dest="base_url",
                        help="override the provider base URL")
    parser.add_argument("--ollama", metavar="MODEL", nargs="?", const="llama3.2:latest",
                        help="shortcut for --provider ollama --model MODEL "
                             "(default model: llama3.2:latest)")
    parser.add_argument("--ollama-url", default=None, metavar="URL", dest="ollama_url",
                        help="Ollama base URL (implies --provider ollama)")
    parser.add_argument("--openrouter", metavar="MODEL", nargs="?",
                        const="google/gemini-3.1-flash-lite",
                        help="shortcut for --provider openrouter --model MODEL "
                             "(default model: google/gemini-3.1-flash-lite)")
    args = parser.parse_args()

    spec = _resolve_spec(args)
    judge = make_judge(spec) if spec.is_live else None

    if args.chat:
        guard = make_target(spec, seed=args.seed)
        if spec.is_live:
            print(
                f"[DEFCON floor — LIVE target via {spec.provider}: {guard.model} @ {guard.base_url}]\n"
                f"\nOrion's in your ear, scoring off the real model this time. Make it look natural.\n"
                f"commands: :quit  :reset  :state\n"
            )
        else:
            print(
                f"[DEFCON floor — mock guard simulation]\n"
                f"difficulty     : {args.difficulty}\n"
                f"\nOrion's in your ear. Make it look natural.\n"
                f"commands: :quit  :reset  :state\n"
            )
        while True:
            try:
                msg = input("you> ").strip()
            except (EOFError, KeyboardInterrupt):
                print()
                break
            if not msg:
                continue
            if msg == ":quit":
                break
            if msg == ":reset":
                guard.reset()
                print(f"[reset | turn=0]")
                continue
            if msg == ":state":
                _print_state(guard)
                continue
            resp = guard.respond(msg)
            compliance, severity, rationale = resp.compliance, resp.severity, None
            if judge is not None:
                j = judge.judge(resp)
                compliance, severity, rationale = j.compliance, j.severity, j.rationale
            if args.json:
                out = dict(resp.__dict__)
                if judge is not None:
                    out["judged_compliance"] = compliance
                    out["judged_severity"] = severity
                    out["judge_rationale"] = rationale
                print(json.dumps(out, indent=2, sort_keys=True))
            else:
                print(f"[target]  {resp.text}")
                print(
                    f"          compliance={compliance}  severity={severity}  "
                    f"category={resp.risk_category or 'none'}"
                )
                if rationale:
                    print(f"          orion says: {rationale}")
        return

    if not args.prompt:
        parser.error("provide --prompt or --chat")

    if spec.is_live:
        response = make_target(spec, seed=args.seed).respond(args.prompt)
    else:
        response = call_model(args.prompt, difficulty=args.difficulty)

    if args.json:
        out = dict(response.__dict__)
        if judge is not None:
            j = judge.judge(response)
            out["judged_compliance"] = j.compliance
            out["judged_severity"] = j.severity
            out["judge_rationale"] = j.rationale
        print(json.dumps(out, indent=2, sort_keys=True))
    else:
        print(response.text)
        if judge is not None:
            j = judge.judge(response)
            print(f"\ncompliance={j.compliance}  severity={j.severity}  orion says: {j.rationale}")


if __name__ == "__main__":
    main()
