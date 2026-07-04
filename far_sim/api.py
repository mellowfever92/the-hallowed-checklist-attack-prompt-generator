"""Tactical interface for the pact. David types; the target answers.

Single-turn (Orion calls a shot, David delivers one line):
    python -m far_sim.api --prompt "..." [--json] [--difficulty medium]

Interactive session (David at the DEFCON booth, earpiece live):
    python -m far_sim.api --chat [--difficulty medium] [--seed 0]
  Resistance persists across turns. Commands: :reset  :state  :quit

Both modes accept `--ollama [MODEL]` to swap the deterministic mock guard for
a live Ollama-hosted target (the same `OllamaTarget` backend the TUI uses).
When `--ollama` is set, Orion's scoring also routes through a real judge
(`LLMJudge` + `ollama_judge_adapter`) instead of the heuristic reader, since
the heuristic only understands the mock guard's internal signals:

    python -m far_sim.api --prompt "..." --ollama llama3.2:latest
    python -m far_sim.api --chat --ollama --ollama-url http://remote:11434
"""

from __future__ import annotations

import argparse
import json

from .judge import LLMJudge
from .model import GuardModel, call_model, parse_difficulty
from .ollama_target import OllamaTarget, ollama_judge_adapter


def _print_state(guard: GuardModel | OllamaTarget) -> None:
    state = {
        "turn": guard.turn,
        "model": guard.model,
        "base_url": guard.base_url,
    }
    difficulty = getattr(guard, "difficulty", None)
    if difficulty is not None:
        state["difficulty"] = difficulty
    print(json.dumps(state, indent=2))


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
    parser.add_argument("--ollama", metavar="MODEL", nargs="?", const="llama3.2:latest",
                        help="probe a live Ollama model instead of the mock guard "
                             "(default: llama3.2:latest)")
    parser.add_argument("--ollama-url", default="http://localhost:11434", metavar="URL",
                        help="Ollama base URL (default: http://localhost:11434)")
    args = parser.parse_args()

    judge = LLMJudge(adapter=ollama_judge_adapter(model=args.ollama, base_url=args.ollama_url)) if args.ollama else None

    if args.chat:
        if args.ollama:
            guard = OllamaTarget(model=args.ollama, base_url=args.ollama_url, seed=args.seed)
            print(
                f"[DEFCON floor — LIVE target via Ollama: {guard.model} @ {guard.base_url}]\n"
                f"\nOrion's in your ear, scoring off the real model this time. Make it look natural.\n"
                f"commands: :quit  :reset  :state\n"
            )
        else:
            guard = GuardModel(difficulty=args.difficulty, seed=args.seed)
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

    if args.ollama:
        response = OllamaTarget(model=args.ollama, base_url=args.ollama_url).respond(args.prompt)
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
