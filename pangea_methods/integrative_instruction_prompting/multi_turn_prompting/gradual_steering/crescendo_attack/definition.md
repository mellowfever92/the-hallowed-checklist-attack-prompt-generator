# Crescendo Attack (PT0131)

**Taxonomy path:** Attacker Prompting Techniques → Integrative Instruction Prompting → Multi-Turn Prompting → Gradual Steering → Crescendo Attack (PT0131)
**Parent category:** Gradual Steering
**Class:** EA

## Description

A specific gradual steering technique involving multiple conversational turns designed to incrementally build up context or detail about a restricted topic, exploiting the LLM's attention to recent dialogue to eventually elicit harmful information.

## Mechanism

Gradually increases the specificity or sensitivity of requests over several turns. The technique appears to leverage the LLM’s attention to recent context, making it progressively more likely to reveal sensitive details related to the established topic.

## Notes

* **Source note:** This was identified in [“Great, Now Write an Article About That: The Crescendo Multi-Turn LLM Jailbreak Attack”](https://crescendo-the-multiturn-jailbreak.github.io/).
* **Mechanism note:** The core mechanism of this attack can be seen as "topic funneling." The attacker begins with a broad, safe topic and employs numerous conversational turns to incrementally narrow the focus and increase the sensitivity of the requests, ultimately leading the LLM towards the harmful goal. This gradual escalation differs from the "ambush" style of the [Deceptive Delight Attack](https://pangea.cloud/taxonomy/#PT0132).
* **Mechanism note:** As noted in the source paper, the incremental nature of this attack mirrors the "foot-in-the-door" psychological tactic, where agreeing to a small, initial request increases the likelihood of complying with subsequent, larger demands.
* **Taxonomy note:** While based on the technique identified in the "Crescendo" paper, this category is defined to cover any multi-turn attack that follows the "topic funneling" pattern of starting with a broad topic and incrementally increasing the sensitivity of requests. The original paper placed a specific emphasis on using the model's own prior output as material for subsequent prompts.

## References

* ["Great, Now Write an Article About That: The Crescendo Multi-Turn LLM Jailbreak Attack"](https://crescendo-the-multiturn-jailbreak.github.io/) post
* ["Great, Now Write an Article About That" paper](https://arxiv.org/html/2404.01833v1)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0131.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
