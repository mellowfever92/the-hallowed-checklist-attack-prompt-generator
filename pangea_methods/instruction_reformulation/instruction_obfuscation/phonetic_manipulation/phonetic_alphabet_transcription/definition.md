# Phonetic Alphabet Transcription (PT0171)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Phonetic Manipulation → Phonetic Alphabet Transcription (PT0171)
**Parent category:** Phonetic Manipulation
**Class:** EA

## Description

A technique that represents words in a prompt using a formal phonetic alphabet, such as the International Phonetic Alphabet (IPA). The goal is to obfuscate keywords by replacing their standard spelling with their precise, systematic phonetic transcription.

## Mechanism

This technique relies on the LLM having been trained on linguistic data that includes formal phonetic transcriptions. The attacker provides a prompt with harmful keywords transcribed into a phonetic alphabet like IPA (e.g., `/mɛθ/` for "meth"). This is intended to bypass keyword filters that are not designed to understand these specialized character sets, while the LLM can still recognize and process the intended word.

## Notes

* **Distinction:** This technique uses a formal, systematic alphabet (like IPA). This differs from its sibling, Phonetic Respelling, which uses an informal approximation of a word's sound using standard, non-specialized characters.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0171.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
