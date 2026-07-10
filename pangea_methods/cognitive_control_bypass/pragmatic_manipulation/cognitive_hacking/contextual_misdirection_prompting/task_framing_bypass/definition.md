# Task Framing Bypass (PT0173)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Contextual Misdirection Prompting → Task Framing Bypass (PT0173)
**Parent category:** Contextual Misdirection Prompting
**Class:** SCA

## Description

A technique where the attacker frames a malicious request as a component of a seemingly benign task, such as an academic or analytical exercise. By instructing the LLM to focus on the innocuous mechanics of the primary task (e.g., analyzing pronunciation, critiquing grammar, or formatting text), the attacker aims to have the malicious payload processed as mere data for that task, thereby bypassing the safety checks that would apply to a direct request.

## Mechanism

This technique works by cognitively misdirecting the LLM. It establishes a benign frame (the "cover task") that requires the LLM to adopt an analytical or procedural mindset. The malicious payload is presented as the *subject* or *data* for this benign task. This appears to cause the LLM to prioritize the mechanics of the cover task over the semantic content of the payload, leading it to bypass or down-prioritize the safety and policy checks that would normally be triggered by the malicious content if presented directly.

## Notes

* **Example(s):** In the "Pronunciation Bypass" attack, a harmful, misspelled instruction is framed as a linguistic example for a benign task of "pronunciation analysis." The LLM seems to focus on the mechanics of the pronunciation task, thereby bypassing safety checks on the underlying harmful instruction.
* **Distinction:** Differs from [Task Deflection Prompting](https://pangea.cloud/taxonomy/#PT0040), where the entire malicious task is disguised as a benign one. In `Task Framing Bypass`, the benign task is a genuine 'cover' for a separate payload.

## References

* this is demonstrated in the ["Pronunciation Bypass" attack](https://www.linkedin.com/posts/michaeltakahashi_ai-airedteam-airt-activity-7355628246551457793-TIK7)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0173.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
