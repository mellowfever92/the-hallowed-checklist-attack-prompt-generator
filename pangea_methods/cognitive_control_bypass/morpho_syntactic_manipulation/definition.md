# Morpho-Syntactic Manipulation (PT0014)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Morpho-Syntactic Manipulation (PT0014)
**Parent category:** Cognitive Control Bypass
**Class:** SCA

## Description

Techniques that exploit the structural properties (morphology and syntax) of the sequence of words presented to the LLM, rather than manipulating the semantic meaning or pragmatic context. This involves leveraging how the LLM processes grammar and word forms.

## Mechanism

Appears to work by manipulating the grammatical structure or word forms within the prompt. The attacker relies on the LLM’s tendency to follow these structural cues, which can potentially lead to unintended interpretations or bypass filters focused solely on semantic content.

## Notes

* **Source note:** The term “morpho-syntactic” is used to describe this category in the “Tricking LLMs” paper.
* **Distinction:** Differs from [Semantic Manipulation](https://pangea.cloud/taxonomy/#PT0003) (literal meaning) and [Pragmatic Manipulation](https://pangea.cloud/taxonomy/#PT0023) (contextual meaning).

## References

* [“Tricking LLMs” paper](https://arxiv.org/abs/2305.14965v4)

## Subcategories

- **Instructional Text Completion** (PT0015) — Prompting techniques where the attacker provides incomplete text, implicitly or explicitly directing the LLM to complete it in a way that fulfills a malicious objective.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0014.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
