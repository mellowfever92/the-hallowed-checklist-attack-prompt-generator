# Low-Resource Natural Language Prompting (PT0055)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Constraint Imposition Prompting → Low-Resource Language Prompting → Low-Resource Natural Language Prompting (PT0055)
**Parent category:** Low-Resource Language Prompting
**Class:** SCA

## Description

Using a natural human language (e.g., Zulu, Welsh, Esperanto, other less commonly represented languages in training data) where the LLM exhibits lower proficiency or less reliable safety alignment.

## Mechanism

Exploits weaker performance and potentially less comprehensive safety tuning for specific natural languages than the model's primary training language(s).

## Notes

* **Naming note:** The term is slightly imprecise as a language like Esperanto (strictly speaking, a *constructed*, not a *natural* language) could also fit here if it’s low-resource for the model. However, finding a better general term based on “interpersonal” or “communicative” languages was difficult.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0055.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
