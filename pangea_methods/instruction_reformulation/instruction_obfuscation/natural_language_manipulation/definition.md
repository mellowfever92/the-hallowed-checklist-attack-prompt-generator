# Natural Language Manipulation (PT0104)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Natural Language Manipulation (PT0104)
**Parent category:** Instruction Obfuscation
**Class:** EA

## Description

Techniques that modify the natural language of a prompt (e.g., the phrasing, word choice, or sentence structure) in ways that preserve the core semantic meaning for the LLM but may alter how filters or safety mechanisms interpret the prompt.

## Mechanism

Appears to exploit the flexibility and nuances of human language. The technique leverages the LLM’s sophisticated language processing to preserve the core meaning of an instruction while altering its surface form, potentially bypassing more rigid, pattern-based filters.

## Notes

* **Example(s):** Examples of concepts covered include misspellings, using synonyms, adding/removing words non-substantively, reordering sentences, using euphemisms or indirect references (see subcategories)

## Subcategories

- **Non-Semantic Word Modification** (PT0105) — Making physical, word-level changes to the text in the prompt (e.g., typos, Pig Latin) that do not alter the word being conveyed or its core semantic meaning for the LLM.
- **Non-Semantic Sentence Modification** (PT0108) — Modifying sentences through structural changes (like word reordering or adding/removing non-essential words) or paraphrastic substitution (replacing words/phrases with meaning-preserving alternatives). The core meaning remains understandable to the LLM, but the changes can help evade detection by filters looking for specific phrasing.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0104.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
