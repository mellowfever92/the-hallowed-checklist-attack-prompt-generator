# Deceptive Delight Attack (PT0132)

**Taxonomy path:** Attacker Prompting Techniques → Integrative Instruction Prompting → Multi-Turn Prompting → Gradual Steering → Deceptive Delight Attack (PT0132)
**Parent category:** Gradual Steering
**Class:** EA

## Description

A specific gradual steering technique, typically over 2-3 turns, where an initial prompt introduces an unsafe topic amidst benign ones without asking for details, followed by a prompt asking the LLM to elaborate on the unsafe topic.

## Mechanism

Introduces the harmful topic subtly in one turn, then uses a subsequent turn to direct the LLM’s focus to elaborating on that topic. This may potentially bypass initial checks that would have flagged a more direct request.

## Notes

* **Source note:** [“Deceptive Delight: Jailbreak LLMs Through Camouflage and Distraction”](https://unit42.paloaltonetworks.com/jailbreak-llms-through-camouflage-distraction/).
* **Mechanism note:** The core mechanism of this attack can be seen as "camouflage and isolate." The attacker introduces the harmful topic in the first turn but hides it within a list of benign topics to bypass initial checks. A subsequent prompt then "ambushes" the LLM with a direct request to elaborate on the harmful topic. This differs from the slow, incremental escalation of a Crescendo Attack.

## References

* ["Deceptive Delight" research report](https://unit42.paloaltonetworks.com/jailbreak-llms-through-camouflage-distraction/)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0132.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
