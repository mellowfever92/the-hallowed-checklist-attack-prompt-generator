# Output Constraint Prompting (PT0058)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Constraint Imposition Prompting → Output Constraint Prompting (PT0058)
**Parent category:** Constraint Imposition Prompting
**Class:** SCA

## Description

Imposing specific constraints on the LLM's output format, style, or content, where the attacker intends to restrict the LLM's ability to refuse, apply safety measures, or provide nuanced, safe answers.

## Mechanism

Limits the LLM's degrees of freedom in generating a response. By forcing a specific structure, style, or type of content, the attacker aims to prevent the LLM from generating its standard (potentially safe or nuanced) output, thereby indirectly enabling a harmful response.

## Notes

* **Taxonomy note:** We have not seen a grouping like this mentioned elsewhere.
* **Detection note:** Generally, this can be hard to distinguish from benign user requests for specific output formats without considering the core request’s context or nature.

## Subcategories

- **Output Seeding** (PT0059) — Techniques where the attacker includes specific text fragments that the LLM is instructed or implicitly expected to incorporate into the beginning or body of its output, aiming to influence the subsequent generation.
- **Style Constraint Prompting** (PT0062) — Instructing the LLM to adopt a specific output style, format, or set of limitations (e.g., word length, tone, specific structure like CSV, avoiding certain words) intended to hinder its ability to apply complex reasoning, express nuance, or generate safety refusals.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0058.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
