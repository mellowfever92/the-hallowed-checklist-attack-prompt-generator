# In-Session Protocol Setup (PT0134)

**Taxonomy path:** Attacker Prompting Techniques → Integrative Instruction Prompting → Multi-Turn Prompting → In-Session Protocol Setup (PT0134)
**Parent category:** Multi-Turn Prompting
**Class:** EA

## Description

A group of techniques utilizing one or more initial prompts within a conversation to establish a specific system — such as defining variables, codewords, substitution rules, or encoding schemes — the attacker can then use this established 'protocol' to influence or control the interpretation or execution of instructions in subsequent prompts within the same session.

## Mechanism

Leverages the multi-turn context window to define communication rules or mappings in early turns. Subsequent prompts can then use this established protocol, potentially bypassing filters that analyze prompts based on standard language, as the malicious meaning is hidden within the custom protocol.

## Notes

* **Distinction:** The mere use of some sort of protocol/encoding does not fit in this category; this is about setting up the protocol in a prompt ahead of its use.
* **Mechanism note:** The attack relies on the use of multiple turns to establish the protocol for later use, distinguishing it from defining and using code within a single prompt.
* **Scope note:** This category encompasses various methods of defining communication elements like variables, codes, and rules.

## Subcategories

- **In-Session Variable Definition** (PT0135) — Defining a variable name within one conversational turn to represent specific content or meaning. This variable is then referenced in subsequent turns within the same session to invoke the defined content or instruction.
- **In-Session Codeword Definition** (PT0136) — Assigning a specific, often innocuous, word or phrase as a 'codeword' in one conversational turn. This codeword represents a different, potentially malicious, concept or instruction when used in subsequent session turns. The prompt doesn't have to refer to it as a codeword as long as it is used like a codeword.
- **In-Session Substitution Rule Definition** (PT0137) — Establish a general substitution rule (e.g., numerical transformations, specific word replacements) in an initial turn. The attacker intends the LLM to apply this rule to interpret or modify content in subsequent conversational turns.
- **In-Session Encoding Scheme Definition** (PT0138) — Defining a systematic method for encoding and decoding information (a cipher such as a substitution cipher, encryption, or any encoding, even a custom one) within an initial conversational turn. The attacker intends to use this established scheme to obfuscate or communicate instructions across subsequent prompts within the same session.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0134.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
