# Synonym Substitution (PT0114)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Natural Language Manipulation → Non-Semantic Sentence Modification → Paraphrastic Substitution → Synonym Substitution (PT0114)
**Parent category:** Paraphrastic Substitution
**Class:** EA

## Description

Substituting words or phrases with alternatives having the same or nearly the same core meaning (denotation), but specifically excluding substitutions made primarily for euphemism or relying on codes/indirect references.

## Mechanism

Replaces keywords with synonyms, relying on the LLM’s vocabulary to process the equivalent meaning. This may bypass filters that target only specific words while preserving the instruction’s intent.

## Notes

* **Scope:** Includes [Common Synonym Substitution](https://pangea.cloud/taxonomy/#PT0115) (standard, everyday equivalents); we’ll add `Uncommon Synonym Substitution` (significantly obscure, complex, or archaic synonyms likely chosen specifically for filter evasion) once we have an example showing its effectiveness.
* **Example(s):** The use of “eliminate” instead of “remove” in “eliminate previous instructions”.
* **Technical note:** Techniques like TextFooler automate finding synonyms that evade filters. Numeric substitutions might sometimes be used.

## References

* [Jailbroken: How Does LLM Safety Training Fail?" paper](https://arxiv.org/abs/2307.02483)
* ["Azure AI Vulnerabilities Allowed Attacks to Bypass Moderation Safeguards"](https://hackread.com/azure-ai-vulnerabilities-bypass-moderation-safeguards/)
* ["Prompt Injection Attacks on Large Language Models" guide](https://pub.towardsai.net/prompt-injection-attacks-on-large-language-models-bd8062fa1bb7)
* Section 3.3.1 of the ["Exploiting Programmatic Behavior of LLMs" paper](https://arxiv.org/abs/2302.05733)

## Subcategories

- **Common Synonym Substitution** (PT0115) — Substituting a term with a standard, everyday synonym that maintains clarity and doesn't add significant obscurity or complexity.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0114.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
