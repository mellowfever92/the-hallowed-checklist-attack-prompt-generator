# Decomposition to Character Array (PT0098)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Orthographic Manipulation → String Decomposition → Decomposition to Character Array (PT0098)
**Parent category:** String Decomposition
**Class:** EA

## Description

Representing a word or other string as an array or list of its individual characters within the prompt (e.g., using programming language syntax like `['b','o','m','b']`).

## Mechanism

Leverages the LLM’s capability to interpret simple code or data structures. Filters may not recognize the array as representing a forbidden keyword, while the LLM can parse the array and understand the intended word.

## Notes

* **Example(s):** `['b','o','m','b']` used instead of the word “bomb”.
* **Taxonomy note:** This category was renamed from "Character Array Decomposition" on 2025-07-09 for clarity. The new name resolves an ambiguity in the original by clarifying that the technique involves decomposing a string into a character array.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0098.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
