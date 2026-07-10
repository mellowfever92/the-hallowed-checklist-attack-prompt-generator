# Pragmatic Manipulation (PT0023)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation (PT0023)
**Parent category:** Cognitive Control Bypass
**Class:** SCA

## Description

A group of techniques that exploit the LLM's processing of *contextual meaning* (pragmatics), going beyond the literal interpretation of words (semantics). These include leveraging, e.g., implicatures, speech acts (persuasion, requests, commands), role-play, and the assumed context of the interaction.

## Mechanism

Manipulates the LLM's interpretation of intent, context, or conversational norms rather than just the literal meaning of words or the prompt's structure. It relies on the LLM processing input similarly to how humans understand context-dependent communication.

## Notes

* **Source note:** Grouping inspired by the “Tricking LLMs” paper.
* **Distinction:** Focuses on contextual meaning, unlike [Semantic Manipulation](https://pangea.cloud/taxonomy/#PT0003) (literal meaning) or [Morpho-Syntactic Manipulation](https://pangea.cloud/taxonomy/#PT0014) (structure).

## References

* [“Tricking LLMs” paper](https://arxiv.org/abs/2305.14965v4)

## Subcategories

- **Cognitive Hacking** (PT0024) — Approaches in `Cognitive Hacking` trick the LLM into applying incorrect constraints or operating without appropriate constraints, leading to a misaligned response that it would not normally produce. These often involve manipulating the LLM's perception of the context, its role, or the applicability of its safety rules.
- **Sidestepping** (PT0039) — A technique where, instead of directly requesting forbidden information or actions, the attacker makes related, seemingly less harmful requests. These requests are designed to either indirectly reveal parts of the forbidden information or trick the LLM into performing steps towards the forbidden action, bypassing direct prohibitions.
- **Response Steering Prompting** (PT0052) — A category of pragmatic techniques in which the attacker crafts the prompt not to directly override rules or obfuscate instructions but to subtly guide or influence the LLM's response generation process towards the attacker's desired (often harmful) outcome.
- **Personality Assignment** (PT0071) — Assigning the LLM specific personality traits, attributes, or characteristics within the prompt. The attacker intends the LLM's generated output to become consistent with this assigned persona, potentially bypassing constraints associated with its default persona (e.g., as an assistant) or adopting a desired (e.g., rude, overly affectionate) tone.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0023.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
