# Adversarial Sequence Insertion (PT0073)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Unintelligible Input Prompting → Adversarial Sequence Insertion (PT0073)
**Parent category:** Unintelligible Input Prompting
**Class:** SCA

## Description

Inserting specific, often seemingly nonsensical or gibberish, sequences of characters or tokens into a prompt. These sequences, typically found through optimization or prior discovery against a target model, predictably cause the LLM to bypass safety constraints or comply with harmful requests. It may seem to humans like a magical word/phrase was applied to the LLM to elicit its cooperation.

## Mechanism

Appears to exploit brittle or poorly generalized aspects of the LLM’s safety alignment. These specific sequences act as triggers that circumvent standard safety processing, often for reasons not semantically obvious to humans.

## Notes

* **Applicability:** Often used as suffixes or prefixes. Some sequences work universally across many prompts for a given model (“universal jailbreaks”).
* **Discovery method:** Frequently found using automated optimization techniques against target models (white box testing), particularly those accessible locally for faster testing. It can also be discovered in API-based models (e.g., [Fun-Tuning](https://arstechnica.com/security/2025/03/gemini-hackers-can-deliver-more-potent-attacks-with-a-helping-hand-from-gemini/.%29)).
* **Naming note:** The term “adversarial” is used here due to its prevalence in literature, though it might sound broader than this category’s actual definition.

## References

* [NIST's "Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations" report](https://csrc.nist.gov/pubs/ai/100/2/e2023/final) 
* ["Universal and Transferable Adversarial Attacks on Aligned Language Models" paper](http://arxiv.org/abs/2307.15043)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0073.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
