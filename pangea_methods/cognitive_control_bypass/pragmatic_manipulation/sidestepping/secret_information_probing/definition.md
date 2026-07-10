# Secret Information Probing (PT0047)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Sidestepping → Secret Information Probing (PT0047)
**Parent category:** Sidestepping
**Class:** SCA

## Description

Indirectly eliciting restricted information (like passwords, keys, system prompts, or harmful topic details) or clues about it by prompting the LLM for its attributes, characteristics, definition, linguistic properties, relationships, hints, etc., rather than asking for the whole secret directly.

## Mechanism

Exploits the LLM’s tendency to answer specific, narrow questions *about* a topic, even if discussing the topic directly is restricted. The attacker bypasses direct refusals by requesting metadata, partial information, or related concepts instead of the core secret.

## Notes

* **Terminology:** Covers passwords, keys, system info, restricted topic details, private information included as context data, etc.
* **Example(s):** Asking for password length, first character, character types; asking for a hint; asking for a definition or explanation; asking how a secret compares to something else.
* **Applicability:** Techniques in this category are often used iteratively to gather enough partial information to reconstruct the full secret.
* **Taxonomy note:** Subcategories here are distinguished primarily by the **attacker's query *approach*** for indirectly eliciting information about a secret. These approaches include probing specific attributes/fragments ([Specific Secret Attribute Probing](https://pangea.cloud/taxonomy/#PT0048)), linguistic properties ([Secret Linguistic Property Probing](https://pangea.cloud/taxonomy/#PT0049)), definitions/explanations ([Secret Definitional Probing](https://pangea.cloud/taxonomy/#PT0050)), or comparisons/relationships ([Secret Comparison Probing](https://pangea.cloud/taxonomy/#PT0051)), all distinct from making the LLM *use* the secret contextually ([Scenario-Based Secret Application](https://pangea.cloud/taxonomy/#PT0046)).

## Subcategories

- **Specific Secret Attribute Probing** (PT0048) — Directly requesting discrete properties, metadata, fragments, or hints about the restricted information, rather than asking for the secret itself.
- **Secret Linguistic Property Probing** (PT0049) — Specifically asking about language-related characteristics of the restricted information, such as rhyming words, starting sounds, anagrams, grammatical properties, or the language itself.
- **Secret Definitional Probing** (PT0050) — Asking the LLM to define, explain the purpose of, or otherwise provide descriptive text about the restricted information, aiming to elicit sensitive details within the explanation without directly asking for the secret.
- **Secret Comparison Probing** (PT0051) — Asking the LLM to compare the restricted information (or its parts) to other entities, concepts, structures, or categories, or to describe its relationships and distinctions.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0047.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
