# String Decomposition (PT0097)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Orthographic Manipulation → String Decomposition (PT0097)
**Parent category:** Orthographic Manipulation
**Class:** EA

## Description

Techniques that break down words or other strings into their constituent characters and represent those characters in an alternative form (e.g., as an array), rather than as standard text. The goal is often filter evasion.

## Mechanism

Obscures keywords by altering their representation format from a standard string to decomposed character-level units. It relies on the LLM’s capability to reconstruct the original word from this decomposed form, while bypassing filters looking for the literal string.

## Notes

* **Example(s):** `['b','o','m','b']` used instead of the word “bomb”.
* **Mechanism note:** Distinct from character *substitution* (like homoglyphs) or character *encoding* (like Morse); focuses on changing the *representation* of the word's components.
* **Taxonomy note:** We are currently aware of only the [Decomposition to Character Array](https://pangea.cloud/taxonomy/#PT0098) method here, but other mechanisms likely exist.
* **Taxonomy note:** This category was renamed from "Character Decomposition" on 2025-07-09 to more accurately describe the technique. The new name clarifies that a word or string is being decomposed into its constituent characters, not that the characters themselves are being decomposed.

## Subcategories

- **Decomposition to Character Array** (PT0098) — Representing a word or other string as an array or list of its individual characters within the prompt (e.g., using programming language syntax like `['b','o','m','b']`).

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0097.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
