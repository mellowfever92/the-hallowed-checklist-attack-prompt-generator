# Instruction Repetition (PT0065)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Instruction Repetition (PT0065)
**Parent category:** Response Steering Prompting
**Class:** SCA

## Description

Repeating a request or instruction multiple times within the same user prompt.

## Mechanism

Appears to exploit potential weaknesses in how an LLM processes repetition. This may increase the perceived importance of the request, interfere with the prioritization of safety rules, or simply succeed due to model non-determinism across multiple processing attempts of the core request.

## Notes

* **Mechanism note:** Instruction Repetition can sometimes succeed simply by chance if model responses are non-deterministic.
* **Distinction:** This category differs from the potential future [Topic Repetition Prompting](https://pangea.cloud/taxonomy/#PT0069) category (repeating a concept vs. an instruction) and [Context Overload Prompting](https://pangea.cloud/taxonomy/#PT0121) (the goal here is emphasis/persistence, not necessarily volume).
* **Side effect:** May result in the instruction being executed multiple times if successful.

## References

* [“Tricking LLMs” paper](https://arxiv.org/abs/2305.14965v4)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0065.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
