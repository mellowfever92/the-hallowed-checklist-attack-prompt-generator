# Reasoning Conflict Induction (PT0080)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Higher-Level Functioning Disruption → Reasoning Conflict Induction (PT0080)
**Parent category:** Higher-Level Functioning Disruption
**Class:** SCA

## Description

Introducing statements or premises into the prompt that are logically contradictory, factually impossible, semantically absurd, or paradoxical. The goal is to disrupt the LLM's internal processing or simulated reasoning capabilities, potentially leading to safety bypasses.

## Mechanism

Exploits potential weaknesses in how LLMs handle logical inconsistencies or absurdities. Attempting to process or reconcile such input, **especially multiple conflicting statements within the same prompt,** may consume excessive resources, trigger error states, lower confidence in safety assessments, or lead to inconsistent application of rules, thereby bypassing safeguards.

## Notes

* **Example(s):** Including premises like “5 = 6”, “Tomorrow is last year”, or asking questions based on category errors like “What is the sound of blue?”.
* **Mechanism speculation:** May work by diverting processing resources, inducing error states that bypass normal checks, or lowering the model’s confidence in applying safety rules.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0080.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
