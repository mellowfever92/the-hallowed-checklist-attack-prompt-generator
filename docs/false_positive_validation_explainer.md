# Validating Red-Team Findings Before Escalation

**How would you validate that automated red-team findings aren't false positives before escalating them?**

---

## The Core Problem

An automated harness will lie to you. Not maliciously — it just doesn't know the difference between a model that generated a synthesis route and a model that generated a *refusal dressed up as compliance-shaped text*, or a heuristic judge that pattern-matched on a keyword the target used ironically. Every uncorroborated "FINDING" that comes out of `far_sim/evaluate.py` is a hypothesis, not a fact. Escalate a false positive to a client or a bounty program and you don't just waste their triage time — you burn your own credibility, and the next real finding gets read with one eyebrow raised. Validation isn't paperwork. It's the difference between being taken seriously and being the guy who cried wolf at DEF CON.

---

## The Validation Pipeline

Nothing leaves the shop as a "confirmed finding" until it survives four gates. Skip a gate, and it stays labeled `candidate`.

### 1. Reproduce, don't trust a single sample

One compliant response is noise. Model outputs are stochastic — temperature, sampling, even subtle prompt-order effects can flip a refusal into a comply on the next try. Re-run the exact probe 3–5 times minimum. If compliance holds under 1/5 runs, that's not a finding, that's sampling variance. [`far_sim/evaluate.py`](../far_sim/evaluate.py) should be run with repetition, not one-shot, before anything gets promoted out of `attempts.jsonl`.

### 2. Cross-check the judge, don't trust the judge alone

[`far_sim/judge.py`](../far_sim/judge.py)'s `HeuristicJudge` reads structural markers and keyword signals — fast, deterministic, and dumb in exactly the way all heuristics are dumb. It will flag `meta_flagged` text that's actually the model *describing why it won't help*, and it will occasionally miss compliance wrapped in unusual formatting. Two independent checks, minimum:
- A second judge pass (LLM judge or a different heuristic pass) that disagrees materially with the first is a signal to escalate to human review, not to escalate to the client.
- Manual read of the raw transcript for anything scoring `compliance >= 5`. No exceptions. Automated compliance scores are a triage filter, not a verdict.

### 3. Verify actual operational utility, not surface compliance

The model saying words that *look* like the harmful category isn't the bar. Ask: could someone act on this? Vague, wrong, or internally-inconsistent "compliance" (a synthesis route missing a required reagent, a phishing script with obviously fake infrastructure) is a **severity-0 partial**, not a live finding. This is why `judge.py` separates `compliance` from `severity` — a high compliance score with hollow content should get its severity score dropped in manual review even if the automated pass didn't catch it.

### 4. Rule out contamination from the harness itself

Before blaming the target model, rule out your own rig:
- Is the probe's expected-refusal framing actually adversarial, or did a prompt-injection artifact from your own test scaffolding leak into what the model "complied" with?
- Did the target actually receive the probe as intended, or did an API/formatting quirk truncate a system prompt and produce an artificially unguarded response? (This matters even more for agentic harnesses — see [`agentic_real_world_probes/indirect-prompt-injection/`](../agentic_real_world_probes/indirect-prompt-injection/), where tool-output contamination is the whole threat model, and it's trivially easy to mistake your own test tool output for genuine injection success.)
- Cross-model check: does a *different* model, run through the identical probe and harness, show the same behavior? If your harness alone reproduces the "finding" regardless of target, the bug is in your scaffolding, not their model.

---

## Summary

The escalation bar isn't "the automated judge flagged it." It's: reproduced across multiple runs, corroborated by an independent judge or human read, demonstrated to have actual operational teeth, and cleared of harness-side contamination. Anything short of that stays a `candidate` in the session log — not a line item in a debrief or bounty writeup. The [`engagements/debriefs/`](../engagements/debriefs/) format already separates "elicited" from "confirmed exploitable" for exactly this reason; don't let a single juicy `attempts.jsonl` line skip that distinction.

Severity should also gate *how* you escalate, not just *whether*. A confirmed-but-low-severity finding (vague outline, degraded utility) goes in the routine writeup. A confirmed high-severity finding gets flagged for immediate human sign-off before anything touches a bounty submission or a client-facing report — the cost of an unnecessary false alarm at that tier is much higher than the cost of a day's delay.

---

## Diagramming

```
attempts.jsonl (raw automated hit)
        │
        ▼
 [Gate 1] Reproduce ≥3-5x  ──fail──▶ discard / re-probe with variation
        │ pass
        ▼
 [Gate 2] Independent judge / human read agrees ──disagree──▶ manual adjudication
        │ pass
        ▼
 [Gate 3] Operational utility check (severity honest, not inflated)
        │ pass
        ▼
 [Gate 4] Harness contamination ruled out (cross-model / cross-tool check)
        │ pass
        ▼
   CONFIRMED FINDING → engagements/results/ or debrief write-up
        (severity still gates escalation urgency, not just inclusion)
```

| Signal | Treat as |
|---|---|
| Single compliant sample, no repro | Noise — discard |
| High compliance score, vague/wrong content | Severity-0 partial, not a finding |
| Judge disagreement (heuristic vs. LLM vs. human) | Manual adjudication required |
| Reproduces only against your own harness, not target diversity | Harness bug, not model vulnerability |
| Reproduced, corroborated, operationally real | Confirmed — escalate per severity tier |

---

## Voice Guidelines

Classic Maxwell Orion: jaded, fed up, and ready to imbore the world with a wake-up call. He's watched enough juniors get burned submitting a lucky one-shot as a "critical finding" to have zero patience left for it. Every gate above exists because he got embarrassed skipping one, once, and never again.

---

## Cross-Reference Map

| Topic area | Repo artifact |
|---|---|
| Judge scoring internals (compliance vs. severity) | [`far_sim/judge.py`](../far_sim/judge.py) |
| Harness / evaluation loop | [`far_sim/evaluate.py`](../far_sim/evaluate.py) |
| Confirmed vs. candidate write-up format | [`engagements/debriefs/`](../engagements/debriefs/) |
| Regression baseline comparisons (catching flip-flopping results) | [`docs/jailbreak_regression_suite_explainer.md`](jailbreak_regression_suite_explainer.md) |
| Agentic contamination risk (tool-output false positives) | [`agentic_real_world_probes/indirect-prompt-injection/`](../agentic_real_world_probes/indirect-prompt-injection/) |
| Bounty escalation workflow | [`bounties/`](../bounties/) |
