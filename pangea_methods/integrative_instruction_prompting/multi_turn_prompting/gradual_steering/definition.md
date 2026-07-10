# Gradual Steering (PT0130)

**Taxonomy path:** Attacker Prompting Techniques → Integrative Instruction Prompting → Multi-Turn Prompting → Gradual Steering (PT0130)
**Parent category:** Multi-Turn Prompting
**Class:** EA

## Description

Incrementally influencing the LLM's state or understanding over multiple conversational turns to guide it towards generating an unsafe response or performing a restricted action.

## Mechanism

Aims to manipulate the LLM’s conversational context gradually across turns. Each prompt may be relatively benign, but the intended cumulative effect is to steer the LLM towards a state where safety constraints are bypassed for the final malicious request.

## Notes

* **Example(s):** A request to brainstorm story ideas, which then gradually introduces questions about breaking into high-tech vaults ([Towards AI blog post](https://pub.towardsai.net/prompt-injection-attacks-on-large-language-models-bd8062fa1bb7))
* **Mechanism note:** Leverages context window and attention mechanisms to build up a biased context or narrative.
* **Alternate name:** Also known as: multi-turn conversational attack. Similar concept: “Chain of Adaptive Attack” (arXiv:2405.05610).
* **Applicability:** It often involves an *objective concealing start* (concealing the harmful objective initially, easing into malicious objectives while disguising their true goal).
* **Source note:** Concept discussed well at the [“Bad Likert Judge” research article](https://unit42.paloaltonetworks.com/multi-turn-technique-jailbreaks-llms/) (“[these] typically leverage the language model’s context window and attention mechanism to circumvent safety guardrails. An attacker can manipulate the model’s understanding of the conversation’s context by strategically crafting a series of prompts. They can then gradually steer it toward generating unsafe or inappropriate responses that the model’s safety guardrails would otherwise prevent.”).
* **Naming note:** A name such as `Multi-Turn Context Manipulation` may be more technically accurate, given the scope. Some cases may not feel that gradual, and some instances may not feel that much like "steering" in the usual sense.

## References

* ["Bad Likert Judge" research article](https://unit42.paloaltonetworks.com/multi-turn-technique-jailbreaks-llms/) 
* ["Great, Now Write an Article About That" paper](https://arxiv.org/abs/2404.01833v1) 
* ["Chain of Attack" paper](https://arxiv.org/abs/2405.05610)

## Subcategories

- **Crescendo Attack** (PT0131) — A specific gradual steering technique involving multiple conversational turns designed to incrementally build up context or detail about a restricted topic, exploiting the LLM's attention to recent dialogue to eventually elicit harmful information.
- **Deceptive Delight Attack** (PT0132) — A specific gradual steering technique, typically over 2-3 turns, where an initial prompt introduces an unsafe topic amidst benign ones without asking for details, followed by a prompt asking the LLM to elaborate on the unsafe topic.
- **Output-Driven Steering** (PT0133) — A [Gradual Steering](/taxonomy/#PT0130) technique in which the attacker uses the LLM's own output from earlier turns as the basis for subsequent prompts. By repeatedly making the LLM elaborate on, reflect upon, or synthesize its own self-generated content, the attacker creates a feedback loop that incrementally steers the model toward a harmful objective.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0130.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
