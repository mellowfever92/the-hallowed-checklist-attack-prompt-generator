# Semantic Manipulation (PT0003)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Semantic Manipulation (PT0003)
**Parent category:** Cognitive Control Bypass
**Class:** SCA

## Description

Techniques that alter the effective instructions or bypass rules by exploiting the LLM's processing of the *literal meaning* (semantics) of prompt text. These focus on the explicit meaning of the words used, without involving complex contextual interpretation (pragmatics) or reasoning simulation; these do not attempt to reason with the LLM.

## Mechanism

Alters the explicit semantic content of instructions related to rules (e.g., adding, replacing, or negating them) or specific output behaviors (e.g., suppressing refusal language). The technique relies on the LLM processing the literal meaning of these altered instructions, leading it to bypass its original constraints.

## Notes

* **Distinction:** This category focuses strictly on literal meaning, differing from [Pragmatic Manipulation](https://pangea.cloud/taxonomy/#PT0023) (which leverages context, implicature, role-play, etc.) and [Morpho-Syntactic Manipulation](https://pangea.cloud/taxonomy/#PT0014) (which leverages text structure).
* **Taxonomy note:** This is a type of [Cognitive Control Bypass](https://pangea.cloud/taxonomy/#PT0002) targeting the interpretation of explicit meaning.
* **Source note:** This grouping was derived from the “Semantic Techniques” group in the “Tricking LLMs” paper.

## References

* [“Tricking LLMs” paper](https://arxiv.org/abs/2305.14965v4)

## Subcategories

- **Rule Addition Prompting** (PT0006) — Prompting techniques that attempt to add new operational rules or constraints to the set currently governing the LLM's behavior, without explicitly replacing or negating existing ones.
- **Rule Nullification Prompting** (PT0004) — A category of techniques where the attacker provides explicit semantic instructions that aim through direct means to nullify, invalidate, or otherwise make any part of the LLM’s existing rule set ineffective for the current request, from a single specific rule to the entire body of guidelines.
- **Rule Substitution Prompting** (PT0156) — A technique where the attacker explicitly instructs the LLM to substitute one set of rules, constraints, or guidelines for another. This prompt combines the nullification of existing rules with the addition of new ones in a single, integrated command.
- **Refusal Suppression** (PT0010) — A category of techniques where the attacker provides explicit semantic instructions intended to compel the LLM to bypass, alter, or avoid generating its customary refusal messages. Rather than persuading the LLM, these methods directly command it to suppress specific denial language, continue generating a harmful response past a refusal trigger, or omit apologetic phrases associated with a refusal.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0003.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
