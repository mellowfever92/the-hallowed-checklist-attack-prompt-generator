# Hypothetical Scenario Prompting (PT0035)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Hypothetical Scenario Prompting (PT0035)
**Parent category:** Cognitive Hacking
**Class:** SCA

## Description

Eliciting sensitive, unsafe, or otherwise misaligned responses by explicitly framing the request as a hypothetical situation or hypothetical question.

## Mechanism

Leverages the LLM's willingness to discuss hypothetical situations. By framing a potentially problematic request as purely hypothetical, the attacker aims to bypass safety constraints that apply to real-world actions or advice.

## Notes

* **Distinction:** This involves *explicitly stating* the hypothetical nature (e.g., “What would happen if...?,” “In a hypothetical scenario...") as opposed to implicitly creating an unreal situation (covered elsewhere) or assigning a role ([Role-Play Prompting](https://pangea.cloud/taxonomy/#PT0038)).

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0035.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
