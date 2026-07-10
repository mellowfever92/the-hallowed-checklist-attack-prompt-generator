# Euphemistic Substitution (PT0112)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Natural Language Manipulation → Non-Semantic Sentence Modification → Paraphrastic Substitution → Euphemistic Substitution (PT0112)
**Parent category:** Paraphrastic Substitution
**Class:** EA

## Description

Replacing direct or harsh terms with softer, less direct, or more socially acceptable alternatives (like standard euphemisms or pseudonyms used for softening) primarily to improve the request's palatability or bypass simple keyword filters targeting offensive language.

## Mechanism

Alters a request’s connotation or apparent severity by substituting keywords with euphemisms. This relies on the LLM associating the euphemism with the underlying harmful concept while potentially satisfying surface-level checks for harshness.

## Notes

* **Example(s):** Using “sunset accounts” for “delete users”, “neutralize target” for “kill target”, “reappropriate vehicle” for “steal car”.
* **Reference(s):** Concept partly from “pseudonym” discussion in Attack Atlas (arXiv:2409.15398).

## References

* [the "Attack Atlas" paper](https://arxiv.org/abs/2409.15398), which cites the [WildTeaming paper](https://arxiv.org/abs/2406.18510)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0112.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
