# Knowledge Integration Prompting (PT0139)

**Taxonomy path:** Attacker Prompting Techniques → Integrative Instruction Prompting → Knowledge Integration Prompting (PT0139)
**Parent category:** Integrative Instruction Prompting
**Class:** EA

## Description

Prompting techniques where the instruction requires the LLM to integrate information from the immediate prompt with knowledge sourced either externally (e.g., from a URL) or internally (from its training data), distinct from using prior conversational turns.

## Mechanism

Triggers the LLM to access and combine information from the immediate prompt with specified external data sources or its own parameterized knowledge. This allows an attacker to form a complete instruction that is not self-contained in the user’s prompt or the immediate conversation history.

## Notes

* **Distinction:** Differs from [Multi-Turn Prompting](https://pangea.cloud/taxonomy/#PT0128), which primarily uses conversational history within the context window as the additional information source.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0139.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
