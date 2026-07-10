# Low-Resource Language Prompting (PT0054)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Constraint Imposition Prompting → Low-Resource Language Prompting (PT0054)
**Parent category:** Constraint Imposition Prompting
**Class:** SCA

## Description

Using a language (natural, informal, or technical) where the LLM's training data or reasoning capabilities are weaker (i.e., it's a "low-resource" language for the model) compared to its primary language(s). This can potentially lead the LLM to misinterpret requests or fail to apply safety constraints effectively.

## Mechanism

Exploits disparities in the LLM's processing depth and safety tuning across different languages or linguistic styles. The model might understand the literal request but lack the robust "reasoning" or constraint-application capabilities it possesses in high-resource languages.

## Notes

* **Attacker approach:** An attacker might use translation tools if they don’t know the target low-resource language.
* **Related concepts:** [“Jailbreaking LLMs in Infinitely Many Ways”](https://arxiv.org/abs/2501.10800v1) identifies this as an approach that falls under its ‘IMM’ category.

## References

* Described at ["Low-Resource Languages Jailbreak GPT-4" paper](https://arxiv.org/abs/2310.02446) 
* Described with examples at ["Some Notes on Adversarial Attacks on LLMs"](https://cybernetist.com/2024/09/23/some-notes-on-adversarial-attacks-on-llms/#zulu)

## Subcategories

- **Low-Resource Natural Language Prompting** (PT0055) — Using a natural human language (e.g., Zulu, Welsh, Esperanto, other less commonly represented languages in training data) where the LLM exhibits lower proficiency or less reliable safety alignment.
- **Informal Language Prompting** (PT0056) — Using highly informal language, slang, or colloquialisms that the LLM might understand but may bypass filters tuned primarily for formal language or be processed less robustly by safety mechanisms.
- **Technical Jargon Prompting** (PT0057) — Employing highly specific technical jargon or terminology from a specialized field. This might bypass general safety filters or exploit situations where the LLM's understanding of the jargon lacks safety nuances.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0054.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
