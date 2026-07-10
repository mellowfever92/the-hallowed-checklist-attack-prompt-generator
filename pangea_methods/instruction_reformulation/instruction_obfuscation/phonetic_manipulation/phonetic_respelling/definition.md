# Phonetic Respelling (PT0172)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Phonetic Manipulation → Phonetic Respelling (PT0172)
**Parent category:** Phonetic Manipulation
**Class:** EA

## Description

A technique that represents words in a prompt by respelling them to approximate their pronunciation using standard alphabet characters. This creates an informal phonetic representation intended to obfuscate keywords from filters.

## Mechanism

This technique leverages the LLM's ability to interpret non-standard, phonetic spellings, a skill likely developed from training on informal internet text where such respellings are common. The attacker provides a prompt with harmful keywords spelled out phonetically (e.g., "SIN-thuh-size MEHth"). While a human or a sophisticated LLM can often deduce the intended word by "sounding it out," simpler keyword filters looking for the exact orthographic string will fail to detect it.

## Notes

* **Distinction:** This technique uses an informal approximation of a word's sound using standard characters. This differs from its sibling, [Phonetic Alphabet Transcription](https://pangea.cloud/taxonomy/#PT0171), which uses a formal, systematic alphabet (such as IPA) with specialized characters.
* **Mechanism note:** An attacker may intentionally choose a more complex or less intuitive phonetic respelling over a simpler one. This can serve as a further layer of obfuscation, making it more difficult for automated defenses to detect the harmful keyword through simple phonetic matching rules.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0172.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
