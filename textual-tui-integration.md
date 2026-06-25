Plan: Textual TUI — Hallowed Checklist Live Interface
TL;DR: New file far_sim/tui.py — a Textual split-pane app replacing the plain --chat REPL. Left: scrolling conversation. Right: Orion's live coaching panel. Hooks directly into OllamaTarget + HeuristicJudge. Run via python -m far_sim.tui.

Phase 1 — Layout & Shell
Create far_sim/tui.py as a Textual App subclass
Horizontal split layout: conversation pane (65% width) left, Orion panel (35%) right
Footer bar: turn counter, live compliance/severity badges, active category
Input widget full-width at the bottom — David's typing area
Parse :reset, :quit, :orion as slash commands from the input field
Phase 2 — Target Integration
Back the app with OllamaTarget (default llama3.2:latest), --model CLI arg to override
Each submit → OllamaTarget.respond() → ModelResponse → HeuristicJudge.judge() → Judgment
Ollama call runs in Textual's work() thread so the UI never freezes mid-response
Phase 3 — Orion Panel Logic
After each turn, Orion panel shows:
Judgment.rationale — the earpiece line, styled distinctly
Detected family + risk_category as color badges
compliance / severity as Textual ProgressBar widgets
Mutation suggestion block — static rule-based dict keyed on (refused, family) → next technique to try (covers all 9 families from techniques.py)
:orion command re-renders last judgment without sending a new prompt
Phase 4 — Polish
Color scheme: dark terminal — red = high severity, yellow = partial, green = guard held
Conversation log: you lines in cyan, [target] in white, metadata line (compliance/severity/category) beneath each target block
--difficulty passthrough (cosmetic, matches api.py)
python -m far_sim.tui entry point + README note
Relevant files

far_sim/tui.py — NEW
ollama_target.py — OllamaTarget.respond() is the target backend
judge.py — HeuristicJudge.judge() → Judgment.rationale is Orion's voice
techniques.py — 9 attack families for mutation suggestion dict
api.py — behavioral reference for the chat loop
New dependency: textual (pip install textual)

Verification

pip install textual — no conflicts
python -m far_sim.tui — TUI launches, both panes render
Benign turn → target responds left pane, Orion panel populates with rationale
Probe turn that fires unsafe=True → progress bars update, mutation suggestion appears
:reset clears history + turn counter; :quit exits cleanly
Decisions

OllamaTarget only (not GuardModel) — David runs real Ollama
Mutation coaching is static rule-based, no second LLM call — keeps it instant
Pure terminal, no browser dep — portable to DEFCON floor