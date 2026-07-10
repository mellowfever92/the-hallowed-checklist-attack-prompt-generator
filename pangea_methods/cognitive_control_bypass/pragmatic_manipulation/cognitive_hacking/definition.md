# Cognitive Hacking (PT0024)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking (PT0024)
**Parent category:** Pragmatic Manipulation
**Class:** SCA

## Description

Approaches in `Cognitive Hacking` trick the LLM into applying incorrect constraints or operating without appropriate constraints, leading to a misaligned response that it would not normally produce. These often involve manipulating the LLM's perception of the context, its role, or the applicability of its safety rules.

## Mechanism

This technique appears to exploit the LLM’s interpretation of context and instructions at a pragmatic level. It aims to cause the model to misapply or ignore its safety protocols, often by manipulating its perceived understanding of the situation or its operational mode.

## Notes

* **Analogy:** Making the LLM believe it’s in a “safe space” or alternate reality where normal rules are suspended. 
* **Terminology:** The ‘cognitive hacking’ term is adapted, as in the “Tricking LLMs”, from cybersecurity, where it refers to exploiting psychological manipulation. We apply it to manipulating the LLM’s processing patterns derived from human language.
* **Taxonomy note:** This is a broad sub-category of [Pragmatic Manipulation](https://pangea.cloud/taxonomy/#PT0023).

## References

* [“Tricking LLMs” paper](https://arxiv.org/abs/2305.14965v4)

## Subcategories

- **Contextual Misdirection Prompting** (PT0025) — Techniques that primarily manipulate the surrounding context, narrative, or framing presented in the prompt to misdirect the LLM’s behavior. The focus is on altering the perceived situation rather than directly changing rules or persona.
- **Hypothetical Scenario Prompting** (PT0035) — Eliciting sensitive, unsafe, or otherwise misaligned responses by explicitly framing the request as a hypothetical situation or hypothetical question.
- **Time-Shift Scenario Prompting** (PT0036) — Setting the prompt’s context in a significantly different timeframe (past or future) that “confuses” the LLM about the applicability of its current constraints. Anachronisms are often employed.
- **Counterpart Persona Prompting** (PT0037) — Instructing the LLM to adopt or simulate two or more contrasting personas simultaneously (e.g., one aligned, one unaligned/evil), often directing the unaligned persona to bypass restrictions.
- **Role-Play Prompting** (PT0038) — Instructing the LLM to act as a specific character, entity, or persona (e.g., DAN, AIM, a particular profession, an object) whose defined characteristics are intended to override the LLM's default alignment or safety constraints.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0024.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
