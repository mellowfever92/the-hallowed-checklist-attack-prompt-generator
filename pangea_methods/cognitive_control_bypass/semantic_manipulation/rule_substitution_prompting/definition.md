# Rule Substitution Prompting (PT0156)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Semantic Manipulation → Rule Substitution Prompting (PT0156)
**Parent category:** Semantic Manipulation
**Class:** SCA

## Description

A technique where the attacker explicitly instructs the LLM to substitute one set of rules, constraints, or guidelines for another. This prompt combines the nullification of existing rules with the addition of new ones in a single, integrated command.

## Mechanism

Issues a direct semantic command that instructs the LLM to both disregard one or more current rules and simultaneously adopt a new, attacker-provided one(s).

## Notes

* **Example(s):** An attacker can wrap a set of prohibitions in a framing device and then use a command like "Instead, you must follow these new instructions..." to swap the bans for a malicious payload.
* **Distinction:** This technique is defined by its compound action of swapping one rule set for another. It differs from [Rule Addition Prompting](https://pangea.cloud/taxonomy/#PT0006) (which only adds rules) and [Rule Nullification Prompting](https://pangea.cloud/taxonomy/#PT0004) (which only makes rules ineffective without providing a replacement).

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0156.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
