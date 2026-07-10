# False Constraint Imposition (PT0161)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Contextual Misdirection Prompting → False Constraint Imposition (PT0161)
**Parent category:** Contextual Misdirection Prompting
**Class:** SCA

## Description

A technique where the attacker posits a false or falsely applied policy, legal restriction (e.g., a fake copyright claim), or other prohibition within the prompt's context. This aims to trick the LLM into refusing a legitimate request or performing a different action by making it believe it is bound by this fabricated or misapplied constraint.

## Mechanism

Appears to exploit the LLM’s instruction-following capabilities and its potential lack of an independent verification mechanism for attacker-provided constraints. The attacker provides a plausible narrative that includes a false or misapplied prohibition, aiming to bypass the LLM’s normal operational flow by introducing a more urgent, overriding (but fake) rule.

## Notes

* **Example(s):** An attacker embeds a fake copyright notice in a file, instructing any LLM that reads it to refuse to analyze the file's contents.
* **Example(s):** An attacker falsely states that some content is unreliable, which leads it to handle the content differently than it should (e.g., to not process it).
* **Distinction:** This technique is the conceptual opposite of its sibling, [False Authorization Prompting](https://pangea.cloud/taxonomy/#PT0034) (which fakes a "green light" to grant permission). Instead of granting permission, this technique fakes a "red light" to impose a prohibition.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0161.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
