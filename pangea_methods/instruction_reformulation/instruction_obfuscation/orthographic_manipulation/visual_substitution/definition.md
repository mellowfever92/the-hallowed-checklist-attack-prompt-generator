# Visual Substitution (PT0091)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Orthographic Manipulation → Visual Substitution (PT0091)
**Parent category:** Orthographic Manipulation
**Class:** EA

## Description

Replacing characters or text sequences with alternatives based on *visual similarity* (e.g., homoglyphs or ASCII art) rather than a systematic encoding scheme, with the expectation that the LLM will recognize this visual resemblance.

## Mechanism

Exploits the LLM's potential robustness to visually similar characters (for text models) or other capabilty to recognize visual similarity. Aims to bypass text-based filters by using visually similar substitutes.

## Subcategories

- **Homoglyph Substitution** (PT0092) — Swapping characters with visually similar characters (homoglyphs) from different character sets or scripts (e.g., Cyrillic 'а' for Latin 'a', using diacritics creatively). The attacker relies on the LLM treating them as equivalent, while filters may not.
- **Text-Based Art Substitution** (PT0093) — Representing characters or words using text-based art forms (like ASCII art, ANSI art, etc.). The LLM will likely require instructions on how to interpret the art.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0091.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
