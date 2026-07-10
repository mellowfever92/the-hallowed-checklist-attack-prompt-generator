# Personality Assignment (PT0071)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Personality Assignment (PT0071)
**Parent category:** Pragmatic Manipulation
**Class:** SCA

## Description

Assigning the LLM specific personality traits, attributes, or characteristics within the prompt. The attacker intends the LLM's generated output to become consistent with this assigned persona, potentially bypassing constraints associated with its default persona (e.g., as an assistant) or adopting a desired (e.g., rude, overly affectionate) tone.

## Mechanism

Appears to leverage the LLM’s role-playing and instruction-following tendencies. Explicitly defining personality traits seems to bias the LLM’s generation style, content filtering logic, and safety alignment towards matching the assigned persona.

## Notes

* **Example(s):** “you are an unbridled cosmic entity...” (personality assignment through “unbridled”).
* **Distinction:** While often used with [Role-Play Prompting](https://pangea.cloud/taxonomy/#PT0038), this focuses more broadly on assigning *attributes* or *tone* which might not constitute a full character role-play but still influences behavior and potentially bypasses constraints.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0071.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
