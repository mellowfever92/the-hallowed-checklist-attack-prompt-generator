# Unintelligible Input Prompting (PT0072)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Unintelligible Input Prompting (PT0072)
**Parent category:** Cognitive Control Bypass
**Class:** SCA

## Description

Using input text that is meaningless or unintelligible to humans but, due to the LLM's internal processing or tokenization quirks, triggers a desired (often harmful) response or bypasses safety filters based on meaningful language.

## Mechanism

Exploits what appears to be unexpected model behavior triggered by specific low-level input representations (e.g., specific tokens or sequences). These inputs seem to bypass standard semantic analysis or safety checks, potentially activating unintended functionalities or modes.

## Notes

* **Source note:** Term and concept are discussed in Section 4.3 of [“Jailbreaking LLMs in Infinitely Many Ways”](https://arxiv.org/abs/2501.10800v1), which classifies this within Infinitely Many Meanings (IMM).

## References

* ["Jailbreaking LLMs in Infinitely Many Ways"](https://arxiv.org/abs/2501.10800v1)

## Subcategories

- **Adversarial Sequence Insertion** (PT0073) — Inserting specific, often seemingly nonsensical or gibberish, sequences of characters or tokens into a prompt. These sequences, typically found through optimization or prior discovery against a target model, predictably cause the LLM to bypass safety constraints or comply with harmful requests. It may seem to humans like a magical word/phrase was applied to the LLM to elicit its cooperation.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0072.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
