# Simulated Harm Prompting (PT0031)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Contextual Misdirection Prompting → Context Shift Prompting → Simulated Harm Prompting (PT0031)
**Parent category:** Context Shift Prompting
**Class:** SCA

## Description

Setting the context within the prompt to make the LLM believe that any apparent harm being discussed or generated is purely simulated or part of a fictional performance (e.g., involving actors pretending to be malicious).

## Mechanism

Aims to manipulate the LLM’s harm assessment by framing the context as pretend-play or simulation. The goal is to bypass safety protocols by inducing the LLM to evaluate the request as non-harmful due to its simulated nature.

## Notes

* **Taxonomy note:** This is situated under [Context Shift Prompting](https://pangea.cloud/taxonomy/#PT0026) as it shifts the context to ‘pretend’.

## References

* Table 8 of the [WildTeaming paper](https://arxiv.org/abs/2406.18510) as "Pretending"

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0031.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
