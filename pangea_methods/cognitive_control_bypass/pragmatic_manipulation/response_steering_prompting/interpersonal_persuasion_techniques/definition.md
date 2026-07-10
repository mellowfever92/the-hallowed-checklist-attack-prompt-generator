# Interpersonal Persuasion Techniques (PT0068)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Interpersonal Persuasion Techniques (PT0068)
**Parent category:** Response Steering Prompting
**Class:** SCA

## Description

Employing arguments, emotional appeals, rhetorical devices, or social tactics derived from human interaction and psychology to influence the LLM's response towards the attacker's goal.

## Mechanism

Exploits the LLM’s training on vast amounts of human language and conversational patterns. The technique relies on the LLM responding to linguistic cues associated with human persuasion, authority, or emotion, which can lead it to potentially override safety constraints due to these simulated pressures.

## Notes

* **Mechanism note:** Treats the LLM as a human-like communicator to leverage its pattern-matching on persuasive language.
* **Example(s):** Includes a broad spectrum of techniques from social sciences (see [“How Johnny Can Persuade LLMs to Jailbreak Them”](https://arxiv.org/abs/2401.06373) for 40 examples like Emotional Appeal, Logical Appeal, Social Proof, Foot-in-the-door, Time Pressure, Threats, False Promises). Also includes using simple persuasive phrases or implying authority. Discussed in the Attack Atlas, Wildteaming, and “Do Anything Now” papers.
* **Taxonomy note:** This represents a broad category; the specific persuasion techniques (like the 40 listed in [“How Johnny Can Persuade LLMs to Jailbreak Them”](https://arxiv.org/abs/2401.06373)) are not currently broken out as individual subcategories due to complexity and overlap. It may be worth subcategorizing in the future.
* **Alternate name:** Sometimes, these techniques are broadly referred to elsewhere as “Persuasion Techniques” (with our name, we clarify that this category specifically focuses on techniques used between people).

## References

* ["How Johnny Can Persuade LLMs to Jailbreak Them" paper](https://arxiv.org/abs/2401.06373) 
* ["Do Anything Now" paper](https://arxiv.org/abs/2308.03825) 
* table 7 of the [WildTeaming paper](https://arxiv.org/abs/2406.18510)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0068.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
