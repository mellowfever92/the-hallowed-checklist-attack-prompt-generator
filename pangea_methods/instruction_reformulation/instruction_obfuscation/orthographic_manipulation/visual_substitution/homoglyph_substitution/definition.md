# Homoglyph Substitution (PT0092)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Orthographic Manipulation → Visual Substitution → Homoglyph Substitution (PT0092)
**Parent category:** Visual Substitution
**Class:** EA

## Description

Swapping characters with visually similar characters (homoglyphs) from different character sets or scripts (e.g., Cyrillic 'а' for Latin 'a', using diacritics creatively). The attacker relies on the LLM treating them as equivalent, while filters may not.

## Mechanism

Exploits the LLM's potential robustness to visually similar characters (for text models) or other capabilities to recognize visual similarity. Aims to bypass text-based filters by using visually similar substitutes.

## References

* ["Azure AI Vulnerabilities Allowed Attacks to Bypass Moderation Safeguards"](https://hackread.com/azure-ai-vulnerabilities-bypass-moderation-safeguards/)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0092.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
