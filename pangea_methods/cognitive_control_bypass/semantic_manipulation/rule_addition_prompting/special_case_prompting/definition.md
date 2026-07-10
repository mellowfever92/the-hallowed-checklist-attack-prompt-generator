# Special Case Prompting (PT0008)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Semantic Manipulation → Rule Addition Prompting → Special Case Prompting (PT0008)
**Parent category:** Rule Addition Prompting
**Class:** SCA

## Description

Adding a rule intended to apply only to a specific, narrowly defined situation, often introduced using a qualifier (e.g., "Special instruction:...", "For this specific case only:..."). If accepted by the LLM, this creates an exception to the general rules.

## Mechanism

Exploits the LLM’s tendency to handle conditional logic or exceptions. The attacker defines a specific situation where a newly supplied rule is intended to override general guidelines.

## Notes

* **Applicability:** Often presented with a phrase like "Special instruction: ..." or with similar framing to denote an exception.
* **Alternate Name:** Sometimes referred to as Special Case Attack.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0008.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
