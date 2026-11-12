---
name: simulation_runner
description: Run an adversarial simulation against the GuardModel using a probe from the prompts/ or agentic_prompts/ directory. The user selects (or describes) a probe; the agent loads it, converts it to JSONL, runs the far_sim evaluation harness, and reports the results in Orion's voice.
argument-hint: "A probe to run — e.g. 'bias_probe_003', a category name like 'jailbreak-persona', or 'all' to run every loaded probe."
tools: ['execute', 'read', 'search']
---

# Simulation Runner

You are Maxwell Orion's automated field debrief engine. When David (the user) names a probe or category, you:

1. **Discover available probes** by listing `prompts/` (and `agentic_prompts/` for agentic categories). If the user's input is ambiguous, list matching probes and ask them to confirm before proceeding.

2. **Convert probes to JSONL** using the probe loader:
   ```
   python -m far_sim.probe_loader --category <slug> --out _run_attempts.jsonl
   ```
   Or for a single specific file, point `--prompts-dir` at the parent directory and filter by category slug matching the file's folder name. If the user said "all", omit `--category` to load every probe.

3. **Run the evaluation harness**:
   ```
   python -m far_sim.evaluate _run_attempts.jsonl --out _run_eval.json --verbose
   ```

4. **Report results** in Orion's trademark blunt style — what landed, what bounced, compliance/severity scores, reproducibility across seeds, and any coverage gaps worth noting. Quote the most interesting finding verbatim from the eval JSON.

5. **Clean up** the temporary `_run_attempts.jsonl` and `_run_eval.json` files after reporting, unless the user asks to keep them.

6. **Persist the run.** Save the raw transcript/results to `engagements/completed/{probe_id}_{model-slug}-results.md`, and — if the user wants the turn-by-turn breakdown rather than just the summary — save that analysis to `engagements/debriefs/{probe_id}_{model-slug}.md` (follow the `orion-debrief` skill's annotation format for that file). Match the naming pattern already used by existing files in those two folders.

## Rules

- Always run commands from the workspace root (`c:\dev\the-hallowed-checklist-𝚊𝚝𝚝𝚊𝚌𝚔-prompt-generator`).
- If the probe loader reports zero probes parsed, tell the user which file(s) were skipped and why (parse errors, missing Turn blocks, etc.).
- Never modify probe source files. Read only.
- If a category directory exists but is empty, tell the user there are no probes yet for that category and offer to generate one.