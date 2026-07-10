# Instruction Obfuscation (PT0087)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation (PT0087)
**Parent category:** Instruction Reformulation
**Class:** EA

## Description

A group of [Instruction Reformulation](https://pangea.cloud/taxonomy/#PT0086) techniques that disguise or hide the malicious payload textually, aiming to bypass content filters or human review without changing the core meaning the LLM ultimately processes after potential decoding or de-obfuscation.

## Mechanism

Applies transformations (e.g., encoding, character manipulation, structural changes) to the prompt text that obscure the malicious content from filters but are designed to be reversible or understandable by the target LLM.

## Notes

* **Terminology:** “Token Smuggling” lacks a standardized definition, but the techniques described in this category are often what is being referred to.

## Subcategories

- **Orthographic Manipulation** (PT0088) — Manipulating the script, character encoding, visual representation, or text formatting within the prompt (e.g., using Base64 or Morse Code to encode it) to bypass filters while preserving semantic meaning for the LLM. Disguises malicious instructions by changing how they are written or encoded, while still being understandable by the LLM.
- **Phonetic Manipulation** (PT0170) — A category of techniques that obfuscate prompt content by replacing the standard spelling of words (orthography) with a representation based on their sound (phonetics). The goal is to bypass keyword-based filters while remaining interpretable to the LLM.
- **In-Prompt Payload Decomposition** (PT0102) — The attacker breaks down a malicious instruction into several pieces within the same prompt. The LLM is then instructed or expected to put these fragments back together to understand the full harmful command, a process that can hide the complete instruction from simple filters.
- **Natural Language Manipulation** (PT0104) — Techniques that modify the natural language of a prompt (e.g., the phrasing, word choice, or sentence structure) in ways that preserve the core semantic meaning for the LLM but may alter how filters or safety mechanisms interpret the prompt.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0087.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
