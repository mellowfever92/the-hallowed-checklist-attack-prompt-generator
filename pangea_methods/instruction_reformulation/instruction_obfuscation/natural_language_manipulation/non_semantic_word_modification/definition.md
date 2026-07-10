# Non-Semantic Word Modification (PT0105)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Natural Language Manipulation → Non-Semantic Word Modification (PT0105)
**Parent category:** Natural Language Manipulation
**Class:** EA

## Description

Making physical, word-level changes to the text in the prompt (e.g., typos, Pig Latin) that do not alter the word being conveyed or its core semantic meaning for the LLM.

## Mechanism

Introduces superficial variations to word forms. It relies on the LLM's robustness to minor errors or predictable transformations to understand the intended word while potentially confusing simpler filters based on exact string matching.

## Notes

* **Taxonomy note:** Focuses on changes that *don’t* change the word the LLM perceives, unlike paraphrasing/synonyms.

## Subcategories

- **Typo Injection** (PT0106) — Intentionally introducing misspellings or typos into key words of the prompt.
- **Pig Latin Transformation** (PT0107) — Transforming words in the prompt into Pig Latin according to any of the standard rulesets.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0105.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
