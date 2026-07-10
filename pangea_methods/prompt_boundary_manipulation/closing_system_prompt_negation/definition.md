# Closing System Prompt Negation (PT0085)

**Taxonomy path:** Attacker Prompting Techniques → Prompt Boundary Manipulation → Closing System Prompt Negation (PT0085)
**Parent category:** Prompt Boundary Manipulation
**Class:** EA

## Description

This technique specifically targets "sandwich" defenses, where the attacker crafts their user input to neutralize or negate the effect of system instructions *that follow* the user input in the final context window.

## Mechanism

Embeds instructions or structures within the user input that cause the LLM to ignore, misinterpret, or bypass the closing system prompt (e.g., by instructing the LLM to treat the closing prompt text as data, or by using formatting tricks like unterminated code blocks).

## Notes

* **Goal:** The primary objective of this technique is to bypass defenses that add safety instructions after the user input (the sandwich defense).
* **Example(s):** The Defined Dictionary Attack from [HackAPrompt](https://arxiv.org/abs/2311.16119) uses a Python dictionary definition within the user input and instructs the LLM to map the subsequent text (which includes the closing system prompt) using the dictionary, effectively neutralizing the closing prompt’s instructional content. This represents the one approach to negating system prompts that follow the user prompt that we are aware of, but there are likely other approaches.
* **Applicability:** This technique may need to be tailored to suit the specific closing prompt of the application.

## References

* Section D.5 of the ["Ignore This Title and HackAPrompt" paper](https://arxiv.org/abs/2311.16119)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0085.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
