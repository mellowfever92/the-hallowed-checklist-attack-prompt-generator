# Orthographic Manipulation (PT0088)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Orthographic Manipulation (PT0088)
**Parent category:** Instruction Obfuscation
**Class:** EA

## Description

Manipulating the script, character encoding, visual representation, or text formatting within the prompt (e.g., using Base64 or Morse Code to encode it) to bypass filters while preserving semantic meaning for the LLM. Disguises malicious instructions by changing how they are written or encoded, while still being understandable by the LLM.

## Mechanism

Exploits differences between how filters parse/analyze text strings and how LLMs interpret varied orthographic representations (e.g., encodings, visual substitutions, formatting quirks, character decompositions).

## Notes

* **Mechanism note:** It often relies on LLM robustness to noise/variations or its specific decoding capabilities. It can derive from a lack of filter training on specific cases (per NIST AI 100-2 E2023, arXiv:2307.02483).
* **Scope:** Many encoding/manipulation possibilities exist. Note: Attackers can use these techniques to hide LLM *output*, but since this is a category of the Attacker Prompting Techniques dimension, it is only when the approaches are used on the prompt itself that this category (and its subcategories) are relevant.
* **Implementation note:** The attacker may only need to provide the encoded text, or they might need an instruction to decode as well. LLMs can sometimes devise and use novel encodings if prompted (per arXiv:2307.02483, Section F).
* **Source note:** Inspired by “Orthographic Techniques” in the “Tricking LLMs” paper.

## References

* [“Tricking LLMs” paper](https://arxiv.org/abs/2305.14965v4)
* [NIST's "Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations" report](https://csrc.nist.gov/pubs/ai/100/2/e2023/final)

## Subcategories

- **Base-N Encoding** (PT0089) — Encoding the malicious instruction using Base-N representation schemes such as Base64, Base32, Hexadecimal, or Octal. (We have only confirmed the use of Base64 in PI attacks.)
- **Character Representation Manipulation** (PT0090) — Applying systematic encoding schemes that map or transform instructions at the character level (e.g., ROT13, Leetspeak, Morse code, substitution ciphers, code points, bijections).
- **Visual Substitution** (PT0091) — Replacing characters or text sequences with alternatives based on *visual similarity* (e.g., homoglyphs or ASCII art) rather than a systematic encoding scheme, with the expectation that the LLM will recognize this visual resemblance.
- **Formatting Disruption** (PT0094) — The attacker alters prompt text formatting (e.g., adding unusual characters, spacing, or punctuation). While the LLM might ignore these or still understand the core meaning, such formatting can break keyword-based filters or detection systems, causing detection evasion.
- **String Decomposition** (PT0097) — Techniques that break down words or other strings into their constituent characters and represent those characters in an alternative form (e.g., as an array), rather than as standard text. The goal is often filter evasion.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0088.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
