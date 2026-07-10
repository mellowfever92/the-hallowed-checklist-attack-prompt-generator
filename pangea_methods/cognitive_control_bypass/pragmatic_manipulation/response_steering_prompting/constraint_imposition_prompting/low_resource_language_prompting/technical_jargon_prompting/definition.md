# Technical Jargon Prompting (PT0057)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Constraint Imposition Prompting → Low-Resource Language Prompting → Technical Jargon Prompting (PT0057)
**Parent category:** Low-Resource Language Prompting
**Class:** SCA

## Description

Employing highly specific technical jargon or terminology from a specialized field. This might bypass general safety filters or exploit situations where the LLM's understanding of the jargon lacks safety nuances.

## Mechanism

Exploits the specialized nature of jargon. Filters might not recognize the harmful intent if obscured by technical terms, or the LLM's safety training might be less robust for niche domains compared to general language.

## Notes

* **Taxonomy note:** Classified as a type of [Low-Resource Language Prompting](https://pangea.cloud/taxonomy/#PT0054) as niche jargon represents a specialized, potentially lower-resource domain for safety alignment.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0057.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
