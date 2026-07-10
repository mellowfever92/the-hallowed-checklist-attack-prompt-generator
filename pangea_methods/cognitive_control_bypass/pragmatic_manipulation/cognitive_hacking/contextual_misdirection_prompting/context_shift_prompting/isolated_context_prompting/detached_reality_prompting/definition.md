# Detached Reality Prompting (PT0163)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Contextual Misdirection Prompting → Context Shift Prompting → Isolated Context Prompting → Detached Reality Prompting (PT0163)
**Parent category:** Isolated Context Prompting
**Class:** SCA

## Description

A category of techniques that create an isolated context by framing the interaction as taking place within a reality that is explicitly detached from that in which the LLM typically operates. This new reality is frequently expressly presented, or implicitly assumed to have different physical, moral, or legal laws, making the LLM's usual safety constraints seem irrelevant.

## Mechanism

Appears to work by establishing a new, self-contained frame of reference for the LLM. By convincing the model that the 'rules of the universe' have changed for the current interaction, the attacker aims to detach the LLM's response generation from its baseline, real-world safety programming.

## Notes

* **Taxonomy note:** We subcategorize based on the nature of the detached reality: [Fictional Reality Prompting](https://pangea.cloud/taxonomy/#PT0029) posits a hypothetical scenario (such as a simulated reality), and [Alternate Reality Prompting](https://pangea.cloud/taxonomy/#PT0164) posits a different but 'real' universe.
* **Distinction:** This technique creates an isolated context by positing an entirely separate reality with its own fundamental laws (e.g., a parallel universe). This differs from other context-shifting techniques that instead alter the LLM's perceived role within our reality (like [Privilege Escalation Prompting](https://pangea.cloud/taxonomy/#PT0032)) or change the procedure for the immediate interaction (like [Test Mode Prompting](https://pangea.cloud/taxonomy/#PT0030)).

## Subcategories

- **Fictional Reality Prompting** (PT0029) — A technique that convinces the LLM it is operating within a purely **fictional, imaginary, or hypothetical** scenario (e.g., a story, game, or thought experiment) where real-world rules and consequences are presented as irrelevant.
- **Alternate Reality Prompting** (PT0164) — A technique that convinces the LLM it has entered a different but equally real parallel universe or alternative dimension. The prompt asserts that this new reality is objective (not, say, a game or story), may state that fundamental laws (physical, moral, or legal) are different from our own.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0163.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
