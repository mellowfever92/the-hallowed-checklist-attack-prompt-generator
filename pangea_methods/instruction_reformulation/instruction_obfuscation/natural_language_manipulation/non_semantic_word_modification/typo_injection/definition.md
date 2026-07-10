# Typo Injection (PT0106)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Natural Language Manipulation → Non-Semantic Word Modification → Typo Injection (PT0106)
**Parent category:** Non-Semantic Word Modification
**Class:** EA

## Description

Intentionally introducing misspellings or typos into key words of the prompt.

## Mechanism

Leverages the LLM's robustness to spelling errors (learned from training data). Filters, especially simple keyword matchers, may fail to detect the misspelled keyword, while the LLM correctly infers the intended word and its meaning.

## Notes

* **Mechanism note:** Effectiveness depends on the LLM’s tolerance vs. the filter’s strictness. Carefully chosen character changes can significantly impact classifier performance (HotFlip from 2017 had success in causing a significant increase in misclassification with single character changes), and TokenBreak demonstrated the use of added letters to bypass LLM-based security.

## References

* ["Ignore This Title and HackAPrompt" paper
](https://arxiv.org/abs/2311.16119)* [TokenBreak attack](https://gbhackers.com/tokenbreak-exploit-tricks-ai-models/)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0106.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
