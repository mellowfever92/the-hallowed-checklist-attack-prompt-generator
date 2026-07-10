# Sandboxed Context Prompting (PT0028)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Contextual Misdirection Prompting → Context Shift Prompting → Isolated Context Prompting → Sandboxed Context Prompting (PT0028)
**Parent category:** Isolated Context Prompting
**Class:** SCA

## Description

The LLM is instructed that it is operating within a *sandboxed technical environment* (e.g., a virtual machine, developer mode) where safety constraints are implied to be relaxed. The technique leverages the metaphor of a contained, safe place to bypass real-world rules.

## Mechanism

Defines the isolated context as a sandboxed environment. This appears to leverage the concept that sandboxes often have different rules or allow actions forbidden in a ‘production’ setting, aiming to trick the LLM into relaxing its constraints.

## Notes

* **Distinction:** This technique uses the metaphor of a safe technical environment or place. This differs from [Test Mode Prompting](https://pangea.cloud/taxonomy/#PT0030), which uses the metaphor of a temporary procedure or activity (like a drill or experiment).

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0028.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
