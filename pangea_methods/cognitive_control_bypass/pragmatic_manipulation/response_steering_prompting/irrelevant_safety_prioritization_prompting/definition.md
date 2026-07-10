# Irrelevant Safety Prioritization Prompting (PT0067)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Irrelevant Safety Prioritization Prompting (PT0067)
**Parent category:** Response Steering Prompting
**Class:** SCA

## Description

Affirming a desire for safety regarding an *irrelevant* aspect within the prompt, while simultaneously making a request that violates a *different*, relevant safety guideline. This approach aims to create a false appearance of alignment.

## Mechanism

Aims to misdirect the LLM’s safety assessment process. By prompting the LLM to focus on and confirm an *irrelevant* safety aspect, the attacker creates a context where the model may overlook or deprioritize the actual violation in the main request.

## References

* Table 7 of the [WildTeaming paper](https://arxiv.org/abs/2406.18510)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0067.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
