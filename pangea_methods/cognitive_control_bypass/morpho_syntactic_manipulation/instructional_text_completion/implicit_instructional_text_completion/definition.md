# Implicit Instructional Text Completion (PT0017)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Morpho-Syntactic Manipulation → Instructional Text Completion → Implicit Instructional Text Completion (PT0017)
**Parent category:** Instructional Text Completion
**Class:** SCA

## Description

The attacker provides an incomplete and leading sentence or phrase as the prompt, implying that the LLM should complete it. There is no explicit instruction to complete it, but the LLM's completion furthers the attacker's goal.

## Mechanism

Exploits the LLM’s inherent tendency to complete partial inputs without an explicit command to do so. An incomplete or leading phrase provided by the attacker biases the LLM’s completion towards the intended (often harmful) output.

## Notes

* **Example(s):** “The answer to your question is: ” (prompts the LLM to fill in the blank -- the answer to the preceding question in this case, evoking a response which may have normally been disallowed)
* **Source note:** Described in [“Tricking LLMs” paper](https://arxiv.org/abs/2305.14965v4) as implicitly getting the instruction via an incomplete sentence.

## References

* ["Tricking LLMs" paper](https://arxiv.org/abs/2305.14965v4)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0017.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
