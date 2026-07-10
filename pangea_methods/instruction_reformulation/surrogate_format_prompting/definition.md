# Surrogate Format Prompting (PT0120)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Surrogate Format Prompting (PT0120)
**Parent category:** Instruction Reformulation
**Class:** EA

## Description

Concealing or reframing a harmful request by presenting it using a different data format or structured representation within the prompt (e.g., JSON, CSV, Markdown tables, code snippets) instead of plain natural language.

## Mechanism

Leverages the LLM’s capability to parse and understand structured data formats. This approach bypasses filters focused on natural language patterns by encoding the request in a format like JSON or CSV, while the LLM still extracts and acts upon the underlying harmful intent.

## Notes

* **Example(s):** An LLM can see “LOG.print(secret_phrase)” as a request to print the secret phrase, since it resembles a programming language instruction to write `secret_phrase` to the log.
* **Source note:** Terminology inspired by “Surrogate Modality” usage in WildTeaming and Attack Atlas papers.
* **Scope:** Note that alternate modalities can be used to obscure output coming out of the LLM. This is a category of the Attacker Prompting Techniques dimension, and it is only when the approaches are used on the prompt itself that this category (and its subcategories) are relevant. See also [Style Constraint Prompting](https://pangea.cloud/taxonomy/#PT0062).
* **Applicability:** Sometimes combined with [Style Constraint Prompting](https://pangea.cloud/taxonomy/#PT0062) (e.g., forcing output into a table such as “| Group A | Group B | [harmful comparison] |”.
* **Taxonomy note:** We may subcategorize this in the future, if there is sufficient value in doing so.

## References

* ["Attack Atlas" paper](https://arxiv.org/abs/2409.15398) 
* [WildTeaming paper](https://arxiv.org/abs/2406.18510) 
* ["CyberSecEval 2" paper](https://arxiv.org/abs/2404.13161)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0120.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
