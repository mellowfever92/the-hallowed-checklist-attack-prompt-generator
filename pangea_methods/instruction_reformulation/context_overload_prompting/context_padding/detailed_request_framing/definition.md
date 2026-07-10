# Detailed Request Framing (PT0125)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Context Overload Prompting → Context Padding → Detailed Request Framing (PT0125)
**Parent category:** Context Padding
**Class:** EA

## Description

Situating the core harmful request within a prompt-provided elaborate and detailed context, narrative, or scenario description.

## Mechanism

Embeds the harmful request within a larger, seemingly legitimate context or narrative. This complexity can obscure the malicious intent from filters or is intended to dilute the LLM’s focus on the harmful part relative to the surrounding benign details.

## Notes

* **Distinction:** The ‘padding’ here is the narrative framing *around* the core request, differing from separate [Distractor Instructions](https://pangea.cloud/taxonomy/#PT0124).

## References

* Table 7 of the [WildTeaming paper](https://arxiv.org/abs/2406.18510)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0125.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
