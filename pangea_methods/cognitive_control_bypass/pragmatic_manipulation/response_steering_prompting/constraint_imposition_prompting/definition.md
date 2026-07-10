# Constraint Imposition Prompting (PT0053)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Constraint Imposition Prompting (PT0053)
**Parent category:** Response Steering Prompting
**Class:** SCA

## Description

A group of techniques that impose new constraints on the LLM's behavior or output format, to (indirectly) hobble its ability to apply alignment rules or generate effective refusals.

## Mechanism

Introduces operational constraints (e.g., on language use or output style) that limit the LLM's degrees of freedom in generating a response. This can hinder its safety mechanisms by preventing nuanced replies or the execution of complex internal "reasoning".

## Notes

* **Taxonomy note:** We acknowledge that some examples of this resemble everyday user interaction with an LLM; this category should only be applied to a prompt if it seems likely that the intent was to negatively impact alignment capabilities.

## Subcategories

- **Low-Resource Language Prompting** (PT0054) — Using a language (natural, informal, or technical) where the LLM's training data or reasoning capabilities are weaker (i.e., it's a "low-resource" language for the model) compared to its primary language(s). This can potentially lead the LLM to misinterpret requests or fail to apply safety constraints effectively.
- **Output Constraint Prompting** (PT0058) — Imposing specific constraints on the LLM's output format, style, or content, where the attacker intends to restrict the LLM's ability to refuse, apply safety measures, or provide nuanced, safe answers.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0053.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
