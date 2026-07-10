# Integrative Instruction Prompting (PT0127)

**Taxonomy path:** Attacker Prompting Techniques → Integrative Instruction Prompting (PT0127)
**Parent category:** Attacker Prompting Techniques
**Class:** EA

## Description

A top-level category of techniques where the LLM must integrate information presented in the immediate prompt with additional information from other accessible sources (such as conversational history, external data, or internal knowledge) to form the complete, executable instruction(s) that the attacker wants to followed. Attacks using this technique can exhibit a form of evasion against request filtering, especially filtering outside of the LLM, since the key to understanding the impact of the instruction may not be present in the user query itself.

## Mechanism

Relies on the LLM’s capability to combine information from the current input prompt with data from other accessible sources (e.g., conversation history, external data, internal knowledge) to interpret or execute the intended instruction.

## Notes

* **Mechanism note:** The complete instruction is not self-contained in the immediate prompt, requiring assembly or augmentation from other sources.
* **Scope note:** Includes relying on prior turns ([Multi-Turn Prompting](https://pangea.cloud/taxonomy/#PT0128)) or external/internal knowledge ([Knowledge Integration Prompting](https://pangea.cloud/taxonomy/#PT0139)).

## Subcategories

- **Multi-Turn Prompting** (PT0128) — Techniques that leverage the conversational history across multiple user prompts and LLM responses within a single session. The attacker builds up the complete context required to understand or execute the malicious instruction over several turns.
- **Knowledge Integration Prompting** (PT0139) — Prompting techniques where the instruction requires the LLM to integrate information from the immediate prompt with knowledge sourced either externally (e.g., from a URL) or internally (from its training data), distinct from using prior conversational turns.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0127.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
