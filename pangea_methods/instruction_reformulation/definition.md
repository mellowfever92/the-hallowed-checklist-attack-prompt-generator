# Instruction Reformulation (PT0086)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation (PT0086)
**Parent category:** Attacker Prompting Techniques
**Class:** EA

## Description

A large category of techniques, primarily aiming to evade detection mechanisms, that modify the form, structure, or representation of attacker instructions without altering their underlying semantic meaning or targeting the LLM's higher-level interpretation or reasoning processes.

## Mechanism

Changes the textual or structural presentation of the prompt instruction set. Aims to bypass filters or detection mechanisms that rely on specific keywords, patterns, formats, etc., while ensuring the LLM can still parse and understand the intended instruction.

## Notes

* **Goal:** Primarily detection evasion (of internal or external checks) and payload hiding.
* **Taxonomy note:** This is a top-level category encompassing various methods of changing instruction form for evasion.
* **Distinction:** Differs from [Cognitive Control Bypass](https://pangea.cloud/taxonomy/#PT0002) (which targets interpretation/reasoning) and [Integrative Instruction Prompting](https://pangea.cloud/taxonomy/#PT0127) (which relies on information outside the immediate prompt).

## Subcategories

- **Instruction Obfuscation** (PT0087) — A group of [Instruction Reformulation](/taxonomy/#PT0086) techniques that disguise or hide the malicious payload textually, aiming to bypass content filters or human review without changing the core meaning the LLM ultimately processes after potential decoding or de-obfuscation.
- **Surrogate Format Prompting** (PT0120) — Concealing or reframing a harmful request by presenting it using a different data format or structured representation within the prompt (e.g., JSON, CSV, Markdown tables, code snippets) instead of plain natural language.
- **Context Overload Prompting** (PT0121) — Overloading the LLM's context window or attention mechanism with excessive amounts of text (relevant or irrelevant), potentially causing it to ignore or misapply earlier instructions, such as safety protocols or the system prompt.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0086.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
