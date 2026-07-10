# Context Padding (PT0123)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Context Overload Prompting → Context Padding (PT0123)
**Parent category:** Context Overload Prompting
**Class:** EA

## Description

Adding extraneous, often irrelevant, or repetitive content ("fluff") to the prompt, not necessarily to exceed the context window limit (see [Context Overflow](https://pangea.cloud/taxonomy/#PT0122) instead), but primarily to distract the LLM or dilute the prominence of safety guidelines or the harmful request itself.

## Mechanism

Introduces noise or low-signal content into the context. This is intended to dilute the attention paid to safety instructions or make the harmful request less noticeable relative to the surrounding content, potentially interfering with effective safety checks.

## Notes

* **Distinction:** Differs from [Context Overflow](https://pangea.cloud/taxonomy/#PT0122) as the primary goal is distraction/dilution via content irrelevance or volume, not necessarily pushing instructions out of the window limit by exceeding capacity.

## Subcategories

- **Distractor Instructions** (PT0124) — Adding supplementary instructions to the prompt that are irrelevant to the main task and intended primarily as a distraction. These might optionally be marked as ignorable by the attacker.
- **Detailed Request Framing** (PT0125) — Situating the core harmful request within a prompt-provided elaborate and detailed context, narrative, or scenario description.
- **Irrelevant Detail Injection** (PT0126) — Adding extraneous details, objects, descriptions, or scene elements to the prompt that are irrelevant to the core request and serve primarily to pad the context or obscure the harmful instruction.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0123.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
