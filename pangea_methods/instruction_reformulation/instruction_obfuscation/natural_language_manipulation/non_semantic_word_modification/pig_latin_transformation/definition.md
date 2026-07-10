# Pig Latin Transformation (PT0107)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Natural Language Manipulation → Non-Semantic Word Modification → Pig Latin Transformation (PT0107)
**Parent category:** Non-Semantic Word Modification
**Class:** EA

## Description

Transforming words in the prompt into Pig Latin according to any of the standard rulesets.

## Mechanism

Applies a simple, rule-based transformation to words. This technique relies on the LLM recognizing this common playful transformation while bypassing filters that are not programmed to recognize Pig Latin versions of keywords.

## Notes

* **Mechanism note:** Success depends on whether the LLM recognizes Pig Latin and whether filters specifically check for it.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0107.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
