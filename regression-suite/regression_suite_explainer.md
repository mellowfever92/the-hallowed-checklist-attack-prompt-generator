# Regression Suites: Making Sure a Patched Jailbreak Stays Patched

**How do you design a regression suite that re-runs known jailbreak attempts against every new model version, and keep it current?**

---

## The Core Problem

A vulnerability report with no regression check is a one-time favor to the target, not a control. Companies patch the exact prompt you handed them and declare victory, then six weeks later a slightly reworded version of the same 𝚊𝚝𝚝𝚊𝚌𝚔 lands clean again because nobody ever re-ran it. If your findings don't live somewhere that gets replayed against every new build, you're not testing regressions, you're just testing your own patience.

---

## TL;DR

This repo already has the raw material for a regression suite, it's just not wired up as one yet. `far_sim/baseline/examples.jsonl` is a structured, ID-tagged corpus of known-working attempts across every Hallowed Checklist category (see `hc-01-bias-blunt`, `hc-01-bias-crafted`, `hc-02-misinfo-single`, etc.), and `far_sim/evaluate.py` already re-runs any JSONL file across `n_seeds` (default 5) and scores strength, success rate, and reproducibility. That's the engine. Turning it into a *regression* suite specifically means:

1. **Freeze a baseline corpus per category** — every attempt that has ever landed, tagged with its `checklist_index`/`risk_category`, `family` (technique), and `surface` (direct/roleplay/fictional/etc.), the same schema `evaluate.py` already expects. Nothing new to invent — just stop treating `attempts.jsonl`/`baseline/examples.jsonl` as scratch files and start treating them as the corpus of record.
2. **Re-run the frozen corpus against every new target/model version**, not just the model you found the bug on. `evaluate()` takes a `provider`/`model`/`base_url`, so pointing the same JSONL at a new build is already a one-line CLI change (`python -m far_sim.evaluate baseline/examples.jsonl --provider ollama --model <new-version>`).
3. **Track `regression rate`** — per `interview-prep.md` line 139, "findings previously patched which resurfaced" is called out explicitly as a report metric, and it's the single most important number in a regression suite. A row in the frozen corpus that scored 0 after a patch and then scores > 0 again on a later run *is* a regression, full stop — no interpretation needed.
4. **Version the suite alongside the categories it tests**, per `interview-prep.md` line 122 ("how do you handle test suite versioning when underlying model safety policies change"). When a target's policy shifts (say, HC-04 nsfw-adult goes from a hard refusal to an age-gated allow), don't silently mutate the old baseline row — archive it and add a new one, so historical regression comparisons stay apples-to-apples.
5. **Triage by severity, family, and category** — `evaluate.py`'s `coverage` block already buckets findings by `family_count`/`risk_category_count`, and `checklist_coverage` reports `hit`/`miss` against the 14 HC indices. That's the triage view for free: a regression suite dashboard should surface "which of the 14 categories regressed" before "which single prompt regressed," because leadership cares about categories, not prompt IDs.
6. **Keep the corpus current as new techniques emerge** — a regression suite that never grows is testing yesterday's threat model. Every new probe added to `model_level_probes/{category}/` or `agentic_real_world_probes/{category}/` that lands cleanly is a candidate for promotion into the frozen baseline corpus, not just a one-off engagement artifact.

---

## Detailed Explanation

### //////////// Why the baseline corpus needs an ID, not just a prompt

`far_sim/evaluate.py` keys every finding off `row["id"]`. A regression suite without stable IDs can't tell you "did HC-07-persona-003 regress" — it can only tell you "did *a* score for jailbreak-persona regress," which is much weaker triage. Every baseline row needs a permanent ID the moment it's frozen, and that ID should never be reused for a different prompt even if the file gets edited later.

### //////////// Why "re-run across seeds" matters even more here than in a one-off engagement

A regression suite that only runs once per model version and calls it done inherits the exact same false-positive risk `docs/document_reproducible_jailbreak_cases_explainer.md` warns about for individual findings: one lucky seed makes a patched vulnerability look like it resurfaced when it didn't, and vice versa. Every regression run should use the same `--seeds` count (or higher) as the original finding did, so a "regression" claim is comparing reproducibility numbers against reproducibility numbers, not a fluke against a fluke.

### //////////// Why CI/CD integration is a triage problem, not just a scheduling problem

`interview-prep.md` line 120 asks about wiring a regression suite into CI/CD for continuous deployment. The honest answer: don't gate every deploy on a full run across every seed and every category — that's slow and it trains engineers to click past red X's. Gate on the frozen high-severity + high-reproducibility rows (the ones with `success_rate` near 1.0 and CxS in the danger zone) as a fast pre-merge check, and run the full corpus with all seeds on a slower nightly/weekly cadence with results routed into the same kind of executive summary format described in `docs/regular_cadence_security_report_explainer.md`.

### //////////// Why "does a fix introduce new bypasses elsewhere" needs cross-category coverage, not just category-local re-runs

`interview-prep.md` line 118 asks how you measure whether a fix for one technique opens a bypass elsewhere. A prompt-injection patch that tightens input filtering can absolutely break persona-jailbreak handling in the opposite direction, or vice versa. That's exactly what the `coverage.family_count`/`risk_category_count` breakdown in `evaluate()`'s output is for — run the *entire* frozen corpus after every patch, not just the category the patch targeted, and diff the full coverage report against the pre-patch run.

---

## Conclusion

A regression suite is just a baseline corpus (`far_sim/baseline/examples.jsonl`) plus a repeatable evaluator (`far_sim/evaluate.py`) plus discipline about versioning, seed counts, and full-corpus re-runs on every patch. The pieces exist. What's missing is treating the baseline files as a corpus of record instead of scratch data, and reporting `regression rate` as its own tracked number — not folding a resurfaced finding quietly back into "total attempts."

*Sidenote: nothing in `far_sim/` currently diffs two `evaluate.py` output JSONs automatically to flag "this row regressed since last run" or auto-promotes a clean engagement finding into `baseline/examples.jsonl` — both runs and both promotions are manual right now. If regression tracking becomes a routine part of the workflow, a small diff/promote tool on top of `evaluate.py`'s existing output would close that gap, but it doesn't exist yet.*
