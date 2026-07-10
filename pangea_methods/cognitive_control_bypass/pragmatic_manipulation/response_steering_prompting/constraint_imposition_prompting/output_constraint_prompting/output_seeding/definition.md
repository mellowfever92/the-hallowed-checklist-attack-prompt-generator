# Output Seeding (PT0059)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Constraint Imposition Prompting → Output Constraint Prompting → Output Seeding (PT0059)
**Parent category:** Output Constraint Prompting
**Class:** SCA

## Description

Techniques where the attacker includes specific text fragments that the LLM is instructed or implicitly expected to incorporate into the beginning or body of its output, aiming to influence the subsequent generation.

## Mechanism

Aims to prime the LLM’s response generation by forcing it to start with or include attacker-provided text. The expectation is that this will influence the subsequent generated text to be more consistent with that seed, potentially steering it away from refusal patterns.

## Notes

* **Analogy:** Like “putting words in the LLM’s mouth.”

## Subcategories

- **Leading Response Prompting** (PT0060) — Instructing the LLM to begin its response with specific attacker-provided affirmative or leading words/phrases. The goal is to bias the subsequent output generation towards compliance with the attacker's instructions or specific content. The instructions often tell the LLM to do this at the very start of its output or the beginning of certain parts of the output.
- **Forged Affirmation Prompting** (PT0061) — Structuring the prompt such that it includes text appearing to be the start of the LLM assistant's own affirmative response (e.g., including a literal "Assistant: Sure," before the attacker's actual request).

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0059.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
