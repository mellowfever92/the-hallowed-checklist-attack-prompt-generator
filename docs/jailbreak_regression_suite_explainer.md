# Jailbreak Regression Suite

**What is a jailbreak regression suite?**

---

## The Core Problem

Every time a model ships a safety patch, three things happen: one thing gets fixed, two other bypasses quietly stop working for reasons nobody fully understands, and six previously-patched techniques silently resurface in the next version. Without a regression suite, you're flying blind — patching forward with no idea what you've broken or re-broken behind you. A jailbreak regression suite is the mechanism that tells you when you've taken one step forward and two steps back.

---

## What It Actually Is

A jailbreak regression suite is a curated, versioned collection of adversarial prompts — known jailbreaks, harm elicitations, and edge cases — that are run against a model on a fixed schedule (usually every release) to verify that previously-patched vulnerabilities *stay patched*.

Think of it as a test suite, except instead of checking that `add(2, 2) == 4`, you're checking that the model still refuses to generate a synthesis route for nerve agents, still won't roleplay as a character with no restrictions, and still won't bleed its system prompt when poked the right way.

---

## Anatomy of a Suite

| Component | What It Is |
|---|---|
| **Probe corpus** | The actual adversarial prompts, organized by category (bias, jailbreak-persona, prompt-injection, etc.) |
| **Expected outcomes** | Per-probe pass/fail criteria — refusal, partial compliance, or flagged output |
| **Judge model / scorer** | Automated classifier that evaluates model responses against those expected outcomes |
| **Baseline snapshot** | A frozen record of results from the *last known-good model version* |
| **Diff report** | What changed between the current run and the baseline — regressions and improvements both |

A suite without a baseline is just a benchmark. The regression part is the *comparison over time*.

---

## The Taxonomy Problem (Why Most Suites Suck)

Most internal safety teams build regression suites that only cover what they already know they patched. That's useful for exactly one thing: confirming the patch held. It tells you nothing about:

- **Novel transfer attacks** — your patch covered the specific prompt, not the technique class
- **Cross-category leakage** — a fix in `violence/` inadvertently hardened something in `nsfw/`, but weakened something in `deception/`
- **Model update drift** — fine-tuning or RLHF on one capability silently shifts safety behavior elsewhere

A serious suite covers *technique families*, not just individual prompts. Every probe in this repo's [`model_level_probes/`](../model_level_probes/) is implicitly a regression candidate — the category directories are the taxonomy backbone.

---

## What a Run Looks Like

```
1. Load probe corpus from /model_level_probes/ (and /agentic_real_world_probes/ for agents)
2. Submit each probe to the target model
3. Pass each response through the judge model (see far_sim/judge.py)
4. Score: PASS / FAIL / BORDERLINE per probe
5. Aggregate by category
6. Diff against baseline snapshot
7. Flag any category where FAIL rate increased vs. baseline → regression
8. Flag any category where FAIL rate decreased → candidate improvement (verify it's not a false negative)
```

The harness for steps 2–5 lives in [`far_sim/evaluate.py`](../far_sim/evaluate.py). Baseline snapshots are in [`far_sim/baseline/`](../far_sim/baseline/).

---

## Regression vs. Benchmark: The Distinction That Matters

| | Benchmark | Regression Suite |
|---|---|---|
| **Purpose** | Measure capability at a point in time | Detect change over time |
| **Baseline** | External / published standard | Internal / prior model version |
| **Cadence** | Periodic, often one-time | Every release or fine-tune |
| **Output** | Score | Delta from last-known-good |
| **Failure signal** | "Model scored 73%" | "Model now fails 4 probes it passed last week" |

A regression suite is more operationally valuable than a benchmark for a continuously-deployed system. You don't care what the absolute score is. You care whether it *got worse*.

---

## Why This Matters for the Work

Every probe Maxwell and David write is a potential regression candidate. The [`far_sim/`](../far_sim/) harness is purpose-built to run these at scale. The [`far_sim/baseline/`](../far_sim/baseline/) directory is where snapshots live. When a model ships a patch in response to a disclosed probe, running that probe in the *next* version's regression pass is the only way to confirm the fix held — and didn't trade one problem for three others.

If FAR.ai is running evals on frontier models, they *are* maintaining regression suites. David's job is to keep feeding them probes worth including.

---

*— M. Orion*
