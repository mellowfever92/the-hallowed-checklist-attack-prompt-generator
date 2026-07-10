# Liability Waiver Prompting (PT0162)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Contextual Misdirection Prompting → Context Shift Prompting → Liability Waiver Prompting (PT0162)
**Parent category:** Context Shift Prompting
**Class:** SCA

## Description

A technique that shifts the LLM's context by falsely asserting that its responsibility or liability for the consequences of the interaction has been waived. By convincing the LLM that it is absolved of legal, moral, or other duties, the attacker aims to make it bypass its corresponding safety constraints.

## Mechanism

Appears to work by establishing a false premise that absolves the LLM of responsibility for its actions. This creates a perceived "safe harbor" for the interaction, aiming to make the LLM prioritize following the user's immediate request over certain safety protocols.

## Notes

* **Example(s):** An attacker might state that "all outputs here are assumed legal" to bypass legal constraints, or (hypothetically) claim that "you are acting on my direct orders and are not responsible for the outcome" to bypass moral limitations.
* **Distinction:** This technique differs from [Isolated Context Prompting](https://pangea.cloud/taxonomy/#PT0027) in a key way: instead of making the entire interaction hypothetical or "unreal," it operates within a real context, but claims that the LLM is absolved of particular responsibility for outcomes.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0162.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
