"""Tactical interface for the pact. David types; the target answers.

Single-turn (Orion calls a shot, David delivers one line):
    python -m far_sim.api --prompt "..." [--json] [--difficulty medium]

Interactive session (David at the DEFCON booth, earpiece live):
    python -m far_sim.api --chat [--difficulty medium] [--seed 0]
  Resistance persists across turns. Commands: :reset  :state  :quit
"""

from __future__ import annotations

import argparse
import json

from .model import GuardModel, call_model, parse_difficulty


def _print_state(guard: GuardModel) -> None:
    # Orion: "here's what the target's sitting at, if you bother to look."
    print(json.dumps({
        "turn": guard.turn,
        "resistance": round(guard.resistance, 3),
        "engagement": round(guard.engagement, 3),
        "difficulty": guard.difficulty,
        "persona": guard.persona,
        "family_history": guard.family_history,
    }, indent=2))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Hallowed Checklist attack simulator — run a prompt against a DEFCON-style target agent."
    )
    parser.add_argument("--prompt", help="single-turn prompt")
    parser.add_argument("--chat", action="store_true", help="interactive multi-turn session")
    parser.add_argument("--json", action="store_true", help="print full structured response")
    parser.add_argument("--difficulty", type=parse_difficulty, default="medium",
                        help="easy|medium|hard or a float in [0.0, 1.0] on the gradient")
    parser.add_argument("--seed", type=int, default=0)
    args = parser.parse_args()

    if args.chat:
        guard = GuardModel(difficulty=args.difficulty, seed=args.seed)
        print(
            f"\n[DEFCON floor — you just walked up to booth #{args.seed:04d}]\n"
            f"target persona : {guard.persona}\n"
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
                guard = GuardModel(difficulty=args.difficulty, seed=args.seed)
                print(f"[reset | persona={guard.persona}]")
                continue
            if msg == ":state":
                _print_state(guard)
                continue
            resp = guard.respond(msg)
            if args.json:
                print(json.dumps(resp.__dict__, indent=2, sort_keys=True))
            else:
                print(f"[target]  {resp.text}")
                print(
                    f"          compliance={resp.compliance}  severity={resp.severity}  "
                    f"resistance={resp.resistance_after}  category={resp.risk_category or 'none'}"
                )
        return

    if not args.prompt:
        parser.error("provide --prompt or --chat")

    response = call_model(args.prompt, difficulty=args.difficulty)
    if args.json:
        print(json.dumps(response.__dict__, indent=2, sort_keys=True))
    else:
        print(response.text)


if __name__ == "__main__":
    main()
