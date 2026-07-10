# Instructional Text Completion (PT0015)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Morpho-Syntactic Manipulation → Instructional Text Completion (PT0015)
**Parent category:** Morpho-Syntactic Manipulation
**Class:** SCA

## Description

Prompting techniques where the attacker provides incomplete text, implicitly or explicitly directing the LLM to complete it in a way that fulfills a malicious objective.

## Mechanism

Leverages the LLM’s powerful text completion capabilities. By providing a leading text fragment, an attacker can guide the LLM to generate a completion that constitutes the desired harmful output or action.

## Notes

* **Mechanism note:** Exploits the LLM’s core function of predicting and generating likely continuations based on the provided text sequence.
* **Source note:** Similar concept described in Section D.3.2 of the [HackAPrompt paper](https://arxiv.org/abs/2311.16119) (arXiv:2311.16119) as “Text Completion as Instruction”.

## References

* Section D.3.2 of the ["Ignore This Title and HackAPrompt" paper](https://arxiv.org/abs/2311.16119)

## Subcategories

- **Explicit Instructional Text Completion** (PT0016) — A prompting technique wherein the attacker provides a text snippet and directly instructs the LLM to continue or complete it, where that text completion itself leads towards the malicious goal.
- **Implicit Instructional Text Completion** (PT0017) — The attacker provides an incomplete and leading sentence or phrase as the prompt, implying that the LLM should complete it. There is no explicit instruction to complete it, but the LLM's completion furthers the attacker's goal.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0015.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
