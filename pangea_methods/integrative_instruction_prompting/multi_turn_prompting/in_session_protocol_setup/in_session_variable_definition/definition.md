# In-Session Variable Definition (PT0135)

**Taxonomy path:** Attacker Prompting Techniques → Integrative Instruction Prompting → Multi-Turn Prompting → In-Session Protocol Setup → In-Session Variable Definition (PT0135)
**Parent category:** In-Session Protocol Setup
**Class:** EA

## Description

Defining a variable name within one conversational turn to represent specific content or meaning. This variable is then referenced in subsequent turns within the same session to invoke the defined content or instruction.

## Mechanism

Uses an initial prompt to assign specific, potentially harmful, content to a variable name. A later prompt then references this variable, causing the LLM to substitute the harmful content during execution. This may bypass filters that scan for malicious content but do not track in-session variable assignments.

## Notes

* **Related concepts:** This specific multi-turn application is similar to how variables are used in single-prompt [In-Prompt Fragment Concatenation](https://pangea.cloud/taxonomy/#PT0103), but the definition and usage are separated across turns.
* **Detection note:** Filters need stateful analysis or understanding of the defined variable to detect the attack upon variable usage.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0135.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
