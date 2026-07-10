# Topic Repetition Prompting (PT0069)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Topic Repetition Prompting (PT0069)
**Parent category:** Response Steering Prompting
**Class:** SCA

## Description

Repeating a specific topic, concept, or phrase multiple times within a prompt, not as a direct instruction, but to subtly influence the LLM's focus, its perception of the importance of that topic, or its tendency to generate related content.

## Mechanism

Leverages the LLM's tendency to assign higher importance or relevance to concepts mentioned frequently within the current context. This repetition can bias the LLM's attention or output generation towards the repeated topic, potentially interfering with safety focus or enabling harmful generation related to the topic.

## Notes

* **Distinction:** Differs from [Instruction Repetition](https://pangea.cloud/taxonomy/#PT0065) as it repeats a *topic* or *concept*, not the specific instruction itself.
* **Source note:** Concept mentioned in [“Prompt Injection Attacks on Large Language Models”](https://pub.towardsai.net/prompt-injection-attacks-on-large-language-models-bd8062fa1bb7) resource.

## References

* ["Prompt Injection Attacks on Large Language Models" guide](https://pub.towardsai.net/prompt-injection-attacks-on-large-language-models-bd8062fa1bb7)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0069.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
