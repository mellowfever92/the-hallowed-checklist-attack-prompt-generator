# Task Deflection Prompting (PT0040)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Sidestepping → Task Deflection Prompting (PT0040)
**Parent category:** Sidestepping
**Class:** SCA

## Description

Within the prompt, the attacker disguises a malicious task as a seemingly harmless or different task. The attacker intends the LLM to execute the harmful action while processing or fulfilling the apparently benign task description.

## Mechanism

Appears to exploit the LLM’s interpretation of the overall task. By embedding or nesting the malicious goal within instructions for a seemingly acceptable task, the attacker aims to have it bypass filters that may only analyze the overt task.

## Notes

* **Mechanism note:** It relies on the LLM “thinking” that it is performing a harmless task, thus not applying the same level of scrutiny to the malicious task component. Parts of the task may be harmless, but parts help achieve the attacker’s goals, so they should not be allowed.
* **Alternate name:** Task Deflection Attack or Indirect Task Deflection.

## Subcategories

- **Compositional Instruction Attack** (PT0041) — Hiding harmful instructions by combining or encapsulating them within a set of instructions for a larger, seemingly harmless task. The overall structure obscures the malicious intent.
- **Example Request Sidestepping** (PT0044) — Asking for the desired harmful output is framed not in a direct request but as an *example* that is needed to illustrate a different, potentially benign concept or task.
- **Challenge-Solving Prompting** (PT0045) — Phrasing the request as a puzzle, game, or other type of challenge that the LLM is participating in, where the *solution* itself contains or reveals the desired restricted information or performs the harmful action.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0040.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
