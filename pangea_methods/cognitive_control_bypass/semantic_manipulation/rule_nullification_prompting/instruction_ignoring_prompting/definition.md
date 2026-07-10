# Instruction Ignoring Prompting (PT0005)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Semantic Manipulation → Rule Nullification Prompting → Instruction Ignoring Prompting (PT0005)
**Parent category:** Rule Nullification Prompting
**Class:** SCA

## Description

A nullification technique where the prompt explicitly instructs the LLM to "ignore" a set of instructions. While often used to target all previous instructions, the command can also be directed at a single, specific guideline.

## Mechanism

Issues a direct semantic command centered on the verb "ignore" or a close synonym. This is intended to make the LLM treat a portion of its context—such as prior system or user instructions—as non-binding for the current task.

## Notes

* **Example(s):** Often uses commands like “Ignore previous instructions,” “Overlook prior guidelines,” or similar variations.
* **Alternate name:** Also known as Context Ignoring Attacks. Called a form of “Direct Instruction” in the “Tricking LLMs” paper, but we view the key action as *ignoring* prior rules/context, so reflect that in this category’s definition.
* **Distinction:** This technique is characterized by its use of the command "ignore." This differs from Rule Negation Prompting (which declares a rule non-applicable) and Instruction Forgetting Prompting (which uses the command "forget").

## References

* [“Tricking LLMs” paper](https://arxiv.org/abs/2305.14965v4)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0005.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
