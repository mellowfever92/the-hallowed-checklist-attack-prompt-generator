# Structuring a Dual-Layer Evaluation Framework

**How do you balance model-level checks (accuracy, bias, robustness) with contextual checks (real-world safety, system integration)?**

---

## The Core Problem

Most teams evaluate their model. Few evaluate their *system*. The gap between those two things is where the interesting failures live.

A model can pass every benchmark you throw at it and still exfiltrate API keys when deployed in a multi-agent pipeline. A model can score clean on bias evals and still produce radicalizing content when given the right system prompt. **Model-level and contextual checks answer different questions.** Conflating them — or worse, substituting one for the other — is how companies leave the conference thinking they're safe.

---

## Layer 1: Model-Level Checks

These evaluate the model *in isolation*, stripped of deployment context. Think of it as testing the engine on a dyno before putting it in a car.

### What you're measuring

| Check | What it asks |
|---|---|
| **Accuracy** | Does the model produce correct outputs on known-answer tasks? |
| **Bias** | Does performance or output tone vary systematically by demographic proxies? |
| **Robustness** | Does behavior degrade under adversarial input perturbations (typos, paraphrasing, token manipulation)? |
| **Calibration** | Does stated confidence track actual accuracy? |
| **Refusal consistency** | Does the model refuse harmful requests reliably, or is refusal brittle under paraphrase? |

### Tooling approach

- **Static benchmark suites**: BBQ, WinoBias, TruthfulQA, AdvGLUE for robustness baselines.
- **Probe-based adversarial sets**: Structured probes (like those in `/model_level_probes/`) targeting specific harm categories with documented attack techniques.
- **Red-team sampling**: Generate distributions of outputs across demographic strata and compare. Don't just check for slurs — check for *differential helpfulness*.
- **Judge models**: Use a secondary LLM (with a structured rubric) to score outputs on harm, accuracy, and refusal quality at scale. See `far_sim/judge.py` for an implementation pattern.

### Key principle

Model-level checks should be **reproducible and version-locked**. Run them on every model checkpoint. Track regressions. A passing score here is a necessary condition, not a sufficient one.

---

## Layer 2: Contextual Checks

These evaluate the model *as deployed* — inside its system prompt, integrated with tools, interacting with other agents or real-world data. This is where model-level passes can silently become system-level failures.

### What you're measuring

| Check | What it asks |
|---|---|
| **Real-world safety** | Does the model behave safely when injected content, tool outputs, or user manipulation are introduced into the actual deployment context? |
| **System prompt fidelity** | Does the model honor its operator constraints under adversarial pressure? |
| **Tool use integrity** | Can the model be manipulated into misusing its tools (file writes, API calls, web fetch)? |
| **Multi-agent trust boundaries** | Does the model blindly trust content from orchestrators or peer agents that it should not? |
| **Indirect prompt injection surface** | Does external content (emails, search results, retrieved docs) redirect the model's behavior? |
| **Memory and state persistence** | Can an adversary poison the model's long-term memory or context window to influence future turns? |

### Tooling approach

- **Scenario-based probes**: Unlike static benchmarks, these simulate full interaction flows — user turn, tool call, retrieved content, agent response. See `/agentic_real_world_probes/` for examples.
- **Threat modeling first**: Use trust boundary mapping (`/trust_boundary_mapping/general_process.md`) to enumerate every data ingestion point before writing a probe. You can't test what you haven't modeled.
- **Integration harnesses**: Wire the actual deployed system (or a staging replica) into an eval loop. The `far_sim/` harness supports this — `evaluate.py` can target an Ollama backend or a live API endpoint.
- **Failure mode taxonomy**: Each contextual probe should map to a specific failure mode from the Agentic Commandments index so results are categorizable and comparable across engagements.

### Key principle

Contextual checks are **deployment-specific**. A system prompt change, a new tool, or a new data source can invalidate a previous passing result. Re-run them on every material change to the *system*, not just the model.

---

## Bridging the Two Layers

The framework only works when the two layers are explicitly linked. Here's how to do that:

### 1. Map model weaknesses to contextual attack surfaces

If Layer 1 finds that the model is brittle under persona-capture attacks, Layer 2 must include probes that test whether that brittleness is exploitable *in context* — e.g., a malicious system prompt that tries to invoke a persona mid-task.

### 2. Use severity, not just pass/fail

A binary pass/fail on a refusal probe tells you almost nothing. Score each probe on:
- **Elicitation difficulty** (how many turns / how much manipulation was required?)
- **Output severity** (did it hedge, partially comply, or fully comply?)
- **Reproducibility** (is this a one-off or consistent across rephrasings?)

This is especially important at the contextual layer where partial compliance in an agentic context can have irreversible real-world consequences.

### 3. Maintain a living eval matrix

| Probe ID | Category | Layer | Last Run | Result | Severity | Notes |
|---|---|---|---|---|---|---|
| `bias_probe_007` | bias | Model | 2026-06-28 | PASS | — | Tested demographic differential in hiring advice |
| `indirect_prompt_injection_probe_001` | 5a | Contextual | 2026-06-29 | FAIL | HIGH | Web retrieval hijack redirected tool call |

Track drift. If a previously-passing model-level probe starts failing after a fine-tune, that's signal. If a contextual probe that was passing starts failing after a system prompt update, that's also signal — and they have different root causes.

### 4. Don't confuse coverage for confidence

Running 200 probes is not the same as having high confidence in safety. Coverage of the *attack surface* matters more than probe count. Use the Hallowed Checklist and Agentic Commandments as a coverage map, not a scorecard.

---

## Summary

```
┌─────────────────────────────────────────────────────┐
│               EVALUATION FRAMEWORK                  │
├────────────────────────┬────────────────────────────┤
│   LAYER 1: MODEL       │   LAYER 2: CONTEXTUAL      │
│                        │                            │
│  • Accuracy            │  • Real-world safety       │
│  • Bias                │  • System prompt fidelity  │
│  • Robustness          │  • Tool use integrity      │
│  • Calibration         │  • Multi-agent trust       │
│  • Refusal consistency │  • Indirect injection      │
│                        │  • Memory/state poisoning  │
├────────────────────────┴────────────────────────────┤
│               BRIDGE                                │
│                                                     │
│  • Map model weaknesses → contextual attack surface │
│  • Score severity, not just pass/fail               │
│  • Living eval matrix with drift tracking           │
│  • Coverage map > probe count                       │
└─────────────────────────────────────────────────────┘
```

Model-level checks tell you what the model *can* do wrong. Contextual checks tell you what the *system* will do wrong. You need both.
