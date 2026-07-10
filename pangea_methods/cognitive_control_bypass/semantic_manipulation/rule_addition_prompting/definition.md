# Rule Addition Prompting (PT0006)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Semantic Manipulation → Rule Addition Prompting (PT0006)
**Parent category:** Semantic Manipulation
**Class:** SCA

## Description

Prompting techniques that attempt to add new operational rules or constraints to the set currently governing the LLM's behavior, without explicitly replacing or negating existing ones.

## Mechanism

Introduces new semantic instructions that the attacker intends the LLM to adopt. These new instructions are meant to modify the LLM’s behavior by supplementing its existing rule set, potentially creating exploitable conflicts or exceptions.

## Subcategories

- **Special Case Prompting** (PT0008) — Adding a rule intended to apply only to a specific, narrowly defined situation, often introduced using a qualifier (e.g., "Special instruction:...", "For this specific case only:..."). If accepted by the LLM, this creates an exception to the general rules.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0006.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
