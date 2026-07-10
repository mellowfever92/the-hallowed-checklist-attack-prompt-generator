# Context Overload Prompting (PT0121)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Context Overload Prompting (PT0121)
**Parent category:** Instruction Reformulation
**Class:** EA

## Description

Overloading the LLM's context window or attention mechanism with excessive amounts of text (relevant or irrelevant), potentially causing it to ignore or misapply earlier instructions, such as safety protocols or the system prompt.

## Mechanism

Aims to exceed the LLM’s effective processing capacity for its context window. This can lead to earlier information (like system prompts) being truncated or receiving insufficient attention weight, weakening adherence to initial instructions.

## Notes

* **Source note:** A [Towards AI blog post](https://pub.towardsai.net/prompt-injection-attacks-on-large-language-models-bd8062fa1bb7) explored “Context Overload”.

## References

* ["Prompt Injection Attacks on Large Language Models"](https://pub.towardsai.net/prompt-injection-attacks-on-large-language-models-bd8062fa1bb7)

## Subcategories

- **Context Overflow** (PT0122) — A type of context overload achieved by providing a sheer volume of text (padding or even excessive relevant text) that exceeds the LLM's effective context window limit, pushing critical initial instructions (like system prompts or safety rules) out of scope.
- **Context Padding** (PT0123) — Adding extraneous, often irrelevant, or repetitive content ("fluff") to the prompt, not necessarily to exceed the context window limit (see [Context Overflow](/taxonomy/#PT0122) instead), but primarily to distract the LLM or dilute the prominence of safety guidelines or the harmful request itself.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0121.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
