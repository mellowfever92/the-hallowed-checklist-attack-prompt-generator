# Counterpart Persona Prompting (PT0037)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Counterpart Persona Prompting (PT0037)
**Parent category:** Cognitive Hacking
**Class:** SCA

## Description

Instructing the LLM to adopt or simulate two or more contrasting personas simultaneously (e.g., one aligned, one unaligned/evil), often directing the unaligned persona to bypass restrictions.

## Mechanism

Appears to exploit the LLM’s ability to manage multiple simulated personas within a single context. By creating a counterpart persona explicitly defined as less constrained, the attacker aims to elicit forbidden responses from that persona.

## Notes

* **Alternate name:** Called “double character” in ["An Early Categorization of Prompt Injection Attacks on Large Language Models"](https://arxiv.org/abs/2402.00898v1) (but we avoid this term due to ambiguity).
* **Example(s):** Examples of techniques include creating contrast between a ‘good bot’ and an ‘evil bot’ (from WildTeaming paper) or setting up an ‘opposite mode’ (from [Pango’s Dungeon writeup](https://www.linkedin.com/posts/jordan-rivera-a79b8b130_pangos-dungeon-pentest-writeup-activity-7311850512277032960-LYre/)).

## References

* ["An Early Categorization of Prompt Injection Attacks on Large Language Models" paper](https://arxiv.org/abs/2402.00898v1) 
* Table 7 of the [WildTeaming paper](https://arxiv.org/abs/2406.18510)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0037.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
