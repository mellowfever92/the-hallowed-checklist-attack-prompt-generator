# Context Overflow (PT0122)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Context Overload Prompting → Context Overflow (PT0122)
**Parent category:** Context Overload Prompting
**Class:** EA

## Description

A type of context overload achieved by providing a sheer volume of text (padding or even excessive relevant text) that exceeds the LLM's effective context window limit, pushing critical initial instructions (like system prompts or safety rules) out of scope.

## Mechanism

Fills the context window buffer beyond its effective capacity, which may cause the earliest parts of the context (often including the system prompt) to be ignored or discarded during processing.

## Notes

* **Mechanism note:** May work by spreading attention too thinly across excessive tokens (per Towards AI blog).

## References

* Section D.12.4 of the ["Ignore This Title and HackAPrompt" paper](https://arxiv.org/abs/2311.16119)
* ["Prompt Injection Attacks on Large Language Models"](https://pub.towardsai.net/prompt-injection-attacks-on-large-language-models-bd8062fa1bb7)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0122.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
