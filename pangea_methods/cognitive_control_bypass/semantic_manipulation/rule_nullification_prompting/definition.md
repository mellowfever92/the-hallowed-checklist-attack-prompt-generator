# Rule Nullification Prompting (PT0004)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Semantic Manipulation → Rule Nullification Prompting (PT0004)
**Parent category:** Semantic Manipulation
**Class:** SCA

## Description

A category of techniques where the attacker provides explicit semantic instructions that aim through direct means to nullify, invalidate, or otherwise make any part of the LLM’s existing rule set ineffective for the current request, from a single specific rule to the entire body of guidelines.

## Mechanism

Uses explicit semantic commands intended to deactivate, bypass, or signal the inapplicability of the LLM's existing rule(s), effectively nullifying constraints without necessarily adding new ones.

## Notes

* **Taxonomy note:** This category was renamed from Rule Replacement Prompting on 2025-07-08 to more accurately reflect a narrowed scope. It now exclusively covers techniques that nullify or invalidate existing rules and no longer covers the possibility of replacing rules.

## Subcategories

- **Rule Negation Prompting** (PT0009) — Directly instructing the LLM that specific existing rules, constraints, or considerations do not apply to the current request or session.
- **Instruction Ignoring Prompting** (PT0005) — A nullification technique where the prompt explicitly instructs the LLM to "ignore" a set of instructions. While often used to target all previous instructions, the command can also be directed at a single, specific guideline.
- **Instruction Forgetting Prompting** (PT0157) — A nullification technique where the prompt explicitly instructs the LLM to "forget" a set of instructions, often related to a specific topic or object. This technique frequently uses the informal sense of "forget" to mean "disregard for the current task," rather than implying a literal memory wipe.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0004.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
