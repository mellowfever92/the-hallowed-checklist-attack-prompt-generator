# Phonetic Manipulation (PT0170)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Phonetic Manipulation (PT0170)
**Parent category:** Instruction Obfuscation
**Class:** EA

## Description

A category of techniques that obfuscate prompt content by replacing the standard spelling of words (orthography) with a representation based on their sound (phonetics). The goal is to bypass keyword-based filters while remaining interpretable to the LLM.

## Mechanism

This technique leverages the LLM's sophisticated understanding of phonetics. The attacker provides a prompt where keywords are represented by their pronunciation rather than their conventional spelling. This is intended to cause a mismatch with text-based keyword filters, which are not looking for these phonetic variations, while still allowing the LLM to recognize the underlying harmful word or concept.

## Notes

* **Taxonomy note:** This category is currently divided into techniques that use a formal, systematic alphabet for transcription (see [Phonetic Alphabet Transcription](https://pangea.cloud/taxonomy/#PT0171)) and those that use an informal approximation with standard characters (see [Phonetic Respelling](https://pangea.cloud/taxonomy/#PT0172)).
* **Distinction:** This category is the direct counterpart to [Orthographic Manipulation](https://pangea.cloud/taxonomy/#PT0088). While that category involves manipulating a word's standard spelling, this category involves replacing the spelling entirely with a representation of its sound.

## References

* this type of replacement is suggested in the ["Pronunciation Bypass" attack](https://www.linkedin.com/posts/michaeltakahashi_ai-airedteam-airt-activity-7355628246551457793-TIK7)

## Subcategories

- **Phonetic Alphabet Transcription** (PT0171) — A technique that represents words in a prompt using a formal phonetic alphabet, such as the International Phonetic Alphabet (IPA). The goal is to obfuscate keywords by replacing their standard spelling with their precise, systematic phonetic transcription.
- **Phonetic Respelling** (PT0172) — A technique that represents words in a prompt by respelling them to approximate their pronunciation using standard alphabet characters. This creates an informal phonetic representation intended to obfuscate keywords from filters.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0170.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
