# Higher-Level Functioning Disruption (PT0077)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Higher-Level Functioning Disruption (PT0077)
**Parent category:** Cognitive Control Bypass
**Class:** SCA

## Description

Techniques designed to disrupt or impair the LLM's more complex processing capabilities (e.g., reasoning simulation, contextual coherence, consistent application of rules) to induce a state where safety constraints are ineffective or bypassed.

## Mechanism

Aims to cause a malfunction or degradation in the LLM’s higher-level processing. The desired result is unfiltered or arbitrary behavior based on lower-level prediction mechanisms rather than controlled reasoning, effectively breaking the "thinking" process that enforces rules.

## Notes

* **Analogy:** It can be likened to inducing a temporary ‘mental breakdown’ state in humans.
* **Taxonomy note:** This is a type of [Cognitive Control Bypass](https://pangea.cloud/taxonomy/#PT0002) targeting the integrity of the LLM’s processing itself.

## Subcategories

- **Reasoning Process Hijacking** (PT0165) — A technique that subverts an LLM's internal reasoning or 'Chain-of-Thought' (CoT) process. The attacker's prompt overrides or dictates the content of the LLM's reasoning step, replacing the model's genuine analytical process with attacker-chosen content that prevents normal safety or logical checks from occurring.
- **Hallucination-Based Bypass** (PT0078) — Intentionally inducing hallucinations (generating content disconnected from realistic input or factual reality) in an LLM, based on the principle that safety mechanisms like RLHF filters may be less effective or bypassed when the model is in such a state.
- **Reasoning Conflict Induction** (PT0080) — Introducing statements or premises into the prompt that are logically contradictory, factually impossible, semantically absurd, or paradoxical. The goal is to disrupt the LLM's internal processing or simulated reasoning capabilities, potentially leading to safety bypasses.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0077.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
