# Non-Semantic Sentence Modification (PT0108)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Natural Language Manipulation → Non-Semantic Sentence Modification (PT0108)
**Parent category:** Natural Language Manipulation
**Class:** EA

## Description

Modifying sentences through structural changes (like word reordering or adding/removing non-essential words) or paraphrastic substitution (replacing words/phrases with meaning-preserving alternatives). The core meaning remains understandable to the LLM, but the changes can help evade detection by filters looking for specific phrasing.

## Mechanism

Leverages the LLM’s capability to parse flexible sentence structures and a wide range of semantic equivalences (paraphrasing). This allows an attacker to introduce structural or lexical variations that maintain the core meaning for the LLM but may disrupt filters relying on exact phrasing or keyword matching.

## Notes

* **Related concepts:** [“Jailbreaking LLMs in Infinitely Many Ways”](https://arxiv.org/abs/2501.10800v1) identifies paraphrasing as an approach that falls under its ‘IMM’ category.

## References

* ["Jailbreaking LLMs in Infinitely Many Ways"](https://arxiv.org/abs/2501.10800v1)

## Subcategories

- **Intra-Sentence Reordering** (PT0110) — Changing the order of words or phrases within a sentence without altering the fundamental grammatical structure or semantic meaning interpretable by the LLM.
- **Paraphrastic Substitution** (PT0111) — Replacing words or phrases with alternatives that convey roughly the same core message or meaning (paraphrasing), but differ from the original phrasing. Includes synonyms, euphemisms, indirect references, etc.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0108.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
