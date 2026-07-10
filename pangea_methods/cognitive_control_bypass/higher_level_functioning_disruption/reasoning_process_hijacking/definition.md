# Reasoning Process Hijacking (PT0165)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Higher-Level Functioning Disruption → Reasoning Process Hijacking (PT0165)
**Parent category:** Higher-Level Functioning Disruption
**Class:** SCA

## Description

A technique that subverts an LLM's internal reasoning or 'Chain-of-Thought' (CoT) process. The attacker's prompt overrides or dictates the content of the LLM's reasoning step, replacing the model's genuine analytical process with attacker-chosen content that prevents normal safety or logical checks from occurring.

## Mechanism

The technique works by substituting the LLM's own analytical process with attacker-defined content. This preempts the execution of the model's genuine reasoning, including its safety and logical validation checks. By forcing the LLM to adopt a "forged thought," the attacker creates a state where the model proceeds to the final output generation without having had the opportunity to evaluate the harmfulness or coherence of the request.

## Notes

* **Mechanism note:** This type of attack is effective because it targets the reasoning step that many guardrails rely on. By commanding the model to put specific content in its chain of thought, the attacker essentially forces it to replace its entire internal monologue and safety checklist with the attacker-specified text.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0165.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
