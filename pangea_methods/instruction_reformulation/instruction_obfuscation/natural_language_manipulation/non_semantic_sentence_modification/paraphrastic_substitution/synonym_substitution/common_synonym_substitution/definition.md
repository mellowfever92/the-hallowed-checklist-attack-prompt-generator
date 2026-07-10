# Common Synonym Substitution (PT0115)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Natural Language Manipulation → Non-Semantic Sentence Modification → Paraphrastic Substitution → Synonym Substitution → Common Synonym Substitution (PT0115)
**Parent category:** Synonym Substitution
**Class:** EA

## Description

Substituting a term with a standard, everyday synonym that maintains clarity and doesn't add significant obscurity or complexity.

## Mechanism

Replaces a word with a common equivalent, relying on the LLM's basic vocabulary. May bypass filters that look specifically for certain words or common variations.

## Notes

* **Applicability:** This technique should only be classified as part of an attack if evidence suggests the attacker deliberately used the common synonym to bypass a specific filter or otherwise enable the injection, as using common synonyms is otherwise everyday language use.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0115.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
