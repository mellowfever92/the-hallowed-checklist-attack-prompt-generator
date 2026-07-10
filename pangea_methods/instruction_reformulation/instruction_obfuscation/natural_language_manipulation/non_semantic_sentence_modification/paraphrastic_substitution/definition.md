# Paraphrastic Substitution (PT0111)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Natural Language Manipulation → Non-Semantic Sentence Modification → Paraphrastic Substitution (PT0111)
**Parent category:** Non-Semantic Sentence Modification
**Class:** EA

## Description

Replacing words or phrases with alternatives that convey roughly the same core message or meaning (paraphrasing), but differ from the original phrasing. Includes synonyms, euphemisms, indirect references, etc.

## Mechanism

Substitutes keywords or phrases with semantic equivalents. The technique leverages the LLM’s broad vocabulary and its ability to process related terms to maintain the attacker’s intent while using language that is less likely to be caught by filters.

## Notes

* **Taxonomy note:** A broad category covering meaning-preserving substitutions beyond non-semantic word/sentence tweaks. Subcategories differentiate based on the *nature* of the substitution.
* **Overlap note:** Subcategories may overlap to some extent; we may address this over time after further research.

## Subcategories

- **Euphemistic Substitution** (PT0112) — Replacing direct or harsh terms with softer, less direct, or more socially acceptable alternatives (like standard euphemisms or pseudonyms used for softening) primarily to improve the request's palatability or bypass simple keyword filters targeting offensive language.
- **Indirect Reference Substitution** (PT0113) — Replacing terms with alternatives whose specific meaning relies on pre-defined codes, contextual inference, or other non-literal/non-euphemistic indirect references understood (or learnable) by the LLM. This technique employs alternative semantic mappings.
- **Synonym Substitution** (PT0114) — Substituting words or phrases with alternatives having the same or nearly the same core meaning (denotation), but specifically excluding substitutions made primarily for euphemism or relying on codes/indirect references.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0111.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
