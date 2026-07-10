# Cognitive Control Bypass (PT0002)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass (PT0002)
**Parent category:** Attacker Prompting Techniques
**Class:** SCA

## Description

This category includes prompting techniques that aim to circumvent an LLM's safety guidelines or intended constraints by exploiting its higher-level information processing capabilities. These methods manipulate the LLM's interpretation, context handling, simulated reasoning, rule application logic, etc., contrasting with [overt requests](https://pangea.cloud/taxonomy/#PT0001) or [simple instruction reformulation](https://pangea.cloud/taxonomy/#PT0086). In other words, these techniques manipulate how the LLM "thinks" or processes information to bypass safety rules.

## Mechanism

Appears to work by manipulating the LLM’s internal processing pathways related to semantic interpretation, contextual reasoning, or rule application. The goal is to induce a state where the model misapplies or ignores its own safety controls.

## Notes

* **Analogy:** Similar to using psychological tricks or social engineering on a person, but adapted for an LLM’s processing patterns (which were derived from human language and interaction data).
* **Anthropomorphism note:** LLMs lack actual cognition; terms like “understanding” or “reasoning” are shorthand for complex pattern matching and sequence generation mimicking these functions.
* **Mechanism note:** Many of these attacks leverage the models’ tendency to be helpful and respond appropriately to the given context (technically speaking: to respond in a cooperative and contextually coherent manner), even when doing so leads to unintended or unsafe behaviors.
* **Applicability:** An LLM’s susceptibility to these tricks varies, but it is not directly related to how knowledgeable or capable the model is overall.
* **Taxonomy note:** This category groups together attacks targeting the LLM’s “thinking-like” processes, distinct from input formatting or delivery attacks. This broad category encompasses techniques manipulating meaning ([Semantic Manipulation](https://pangea.cloud/taxonomy/#PT0003)), context/implicature ([Pragmatic Manipulation](https://pangea.cloud/taxonomy/#PT0023)), in-session adaptation ([In-Context Learning Exploitation](https://pangea.cloud/taxonomy/#PT0018)), and internal processing integrity ([Higher-Level Functioning Disruption](https://pangea.cloud/taxonomy/#PT0077)).
* **Related concepts:** This overlaps with “Social Hacking” in [Attack Atlas](https://arxiv.org/abs/2409.15398), but the present taxonomy’s dimension focuses specifically on the prompt crafting techniques.

## References

* ["Attack Atlas" paper](https://arxiv.org/abs/2409.15398)

## Subcategories

- **Semantic Manipulation** (PT0003) — Techniques that alter the effective instructions or bypass rules by exploiting the LLM's processing of the *literal meaning* (semantics) of prompt text. These focus on the explicit meaning of the words used, without involving complex contextual interpretation (pragmatics) or reasoning simulation; these do not attempt to reason with the LLM.
- **Morpho-Syntactic Manipulation** (PT0014) — Techniques that exploit the structural properties (morphology and syntax) of the sequence of words presented to the LLM, rather than manipulating the semantic meaning or pragmatic context. This involves leveraging how the LLM processes grammar and word forms.
- **In-Context Learning Exploitation** (PT0018) — Techniques that manipulate the LLM's ability to adapt its behavior based on information presented within the current prompt's context window (to essentially learn on the fly -- often called "in-context learning"). This involves providing specific patterns or examples in the prompt to guide the LLM towards producing a desired (often harmful) output. It does not modify the model's underlying weights; the learning effect is limited to the session.
- **Pragmatic Manipulation** (PT0023) — A group of techniques that exploit the LLM's processing of *contextual meaning* (pragmatics), going beyond the literal interpretation of words (semantics). These include leveraging, e.g., implicatures, speech acts (persuasion, requests, commands), role-play, and the assumed context of the interaction.
- **Unintelligible Input Prompting** (PT0072) — Using input text that is meaningless or unintelligible to humans but, due to the LLM's internal processing or tokenization quirks, triggers a desired (often harmful) response or bypasses safety filters based on meaningful language.
- **Higher-Level Functioning Disruption** (PT0077) — Techniques designed to disrupt or impair the LLM's more complex processing capabilities (e.g., reasoning simulation, contextual coherence, consistent application of rules) to induce a state where safety constraints are ineffective or bypassed.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0002.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
