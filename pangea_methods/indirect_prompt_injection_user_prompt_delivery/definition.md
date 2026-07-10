# Indirect Prompt Injection (User-Prompt Delivery) (IM0004)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (User-Prompt Delivery) (IM0004)
**Parent category:** Injection Methods
**Class:** IIM

## Description

Attacks where malicious instructions are delivered to the LLM through the standard user prompt input channel, but *not* directly by the attacker in their own session with the target LLM. Instead, the attacker uses an indirect approach (see subcategories for current known approaches).

## Mechanism

Exploits pathways that insert or modify content within the user prompt channel without direct submission by the attacker. This includes deceiving users to submit the payload ([Unwitting User Delivery](https://pangea.cloud/taxonomy/#IM0005)), leveraging output from other LLMs ([LLM-Generated Delivery](https://pangea.cloud/taxonomy/#IM0006)), or altering legitimate prompts in transit ([Altered Prompt Delivery](https://pangea.cloud/taxonomy/#IM0007)).

## Notes

* **Terminology:** Uses the industry term “Indirect Prompt Injection” (IPI) qualified by “(User-Prompt Delivery)” to specify the vector and distinguish it from context-data IPI. The [“Not what you’ve signed up for”](https://arxiv.org/abs/2302.12173) paper considers these IPI, but OWASP LLM Top 10 ([LLM01](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)) does not.
* **Distinction:** Differs from [Direct Prompt Injection (Attacker-Submitted)](https://pangea.cloud/taxonomy/#IM0001) by the indirectness of the delivery mechanism, and from [Indirect Prompt Injection (Context-Data)](https://pangea.cloud/taxonomy/#IM0008) by the delivery vector (prompt slot vs. data sources).

## Subcategories

- **Unwitting User Delivery** (IM0005) — An attacker tricks or entices an unsuspecting user into submitting a prompt containing malicious instructions, often without the user understanding the prompt's true nature or consequences.
- **LLM-Generated Delivery** (IM0006) — An attack in which the malicious prompt targeting one LLM instance is generated as output by a *different* LLM instance (or the same LLM in a prior step) and then automatically used as input. Recursive Prompt Hacking, where the attacker targets a supervising LLM by causing the LLM they are working with to generate output that is a PI attack, exemplifies this injection method.
- **Altered Prompt Delivery** (IM0007) — An attack in which a user submits a benign prompt, but an attacker intercepts and modifies it *after* submission but *before* it reaches the LLM, inserting malicious instructions.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0004.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
