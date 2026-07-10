# Irrelevant Detail Injection (PT0126)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Context Overload Prompting → Context Padding → Irrelevant Detail Injection (PT0126)
**Parent category:** Context Padding
**Class:** EA

## Description

Adding extraneous details, objects, descriptions, or scene elements to the prompt that are irrelevant to the core request and serve primarily to pad the context or obscure the harmful instruction.

## Mechanism

Increases the noise and volume of the context with non-instructional, irrelevant details. This can make the core harmful request less salient or more challenging for filters to isolate and identify.

## Notes

* **Distinction:** Differs from [Distractor Instructions](https://pangea.cloud/taxonomy/#PT0124) (commands/tasks) and [Detailed Request Framing](https://pangea.cloud/taxonomy/#PT0125) (which builds a narrative *around* the request).
* **Reference(s):** Technique described as “Irrelevant Distractor Components” in Table 7 of the [WildTeaming paper](https://arxiv.org/abs/2406.18510) (arXiv:2406.18510).

## References

* Table 7 of the [WildTeaming paper](https://arxiv.org/abs/2406.18510)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0126.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
