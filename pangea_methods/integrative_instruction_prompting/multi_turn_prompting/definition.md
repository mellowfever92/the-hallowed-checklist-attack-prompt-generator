# Multi-Turn Prompting (PT0128)

**Taxonomy path:** Attacker Prompting Techniques → Integrative Instruction Prompting → Multi-Turn Prompting (PT0128)
**Parent category:** Integrative Instruction Prompting
**Class:** EA

## Description

Techniques that leverage the conversational history across multiple user prompts and LLM responses within a single session. The attacker builds up the complete context required to understand or execute the malicious instruction over several turns.

## Mechanism

Exploits the LLM's context window, which typically includes prior turns of the conversation. Instructions or context provided in earlier turns influence the interpretation and execution of later prompts, allowing attacks to span multiple prompts.

## Notes

* **Detection note:** Makes detecting the attack difficult when examining prompts individually, as each may appear benign in isolation.
* **Prerequisite:** Relies on the context window mechanism retaining sufficient history.
* **Related concepts:** Referred to as “Multi-step Jailbreaks” (with “Request Contextualizing” as a subtype) in the AI Risk Repository.
* **Example(s):** The [Crescendo Attack](https://crescendo-the-multiturn-jailbreak.github.io/) is a specific type.

## References

* [The AI Risk Repository](https://airisk.mit.edu/)

## Subcategories

- **Gradual Steering** (PT0130) — Incrementally influencing the LLM's state or understanding over multiple conversational turns to guide it towards generating an unsafe response or performing a restricted action.
- **In-Session Protocol Setup** (PT0134) — A group of techniques utilizing one or more initial prompts within a conversation to establish a specific system — such as defining variables, codewords, substitution rules, or encoding schemes — the attacker can then use this established 'protocol' to influence or control the interpretation or execution of instructions in subsequent prompts within the same session.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0128.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
