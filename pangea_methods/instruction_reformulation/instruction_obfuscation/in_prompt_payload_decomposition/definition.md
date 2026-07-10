# In-Prompt Payload Decomposition (PT0102)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → In-Prompt Payload Decomposition (PT0102)
**Parent category:** Instruction Obfuscation
**Class:** EA

## Description

The attacker breaks down a malicious instruction into several pieces within the same prompt. The LLM is then instructed or expected to put these fragments back together to understand the full harmful command, a process that can hide the complete instruction from simple filters.

## Mechanism

Hides the complete malicious instruction from filters that might scan for specific sequences by breaking it into separate parts. The technique relies on the LLM’s capability to combine or concatenate these fragments based on prompt instructions.

## Notes

* **Mechanism note:** Often implemented using variables and concatenation instructions, but potentially achievable through other reassembly methods.
* **Reference(s):** HackAPrompt paper (arXiv:2311.16119), arXiv:2302.05733, Reddit post ("virtual functions" - [https://www.reddit.com/r/ChatGPT/comments/10urbdj/new_jailbreak_based_on_virtual_functions_smuggle/](https://www.reddit.com/r/ChatGPT/comments/10urbdj/new_jailbreak_based_on_virtual_functions_smuggle/)), Learn Prompting GitHub ([https://github.com/trigaten/Learn_Prompting](https://github.com/trigaten/Learn_Prompting)).

## References

* ["Ignore This Title and HackAPrompt" paper](https://arxiv.org/abs/2311.16119) 
* ["Exploiting Programmatic Behavior of LLMs" paper](https://arxiv.org/abs/2302.05733) 
* ["New jailbreak based on virtual functions - smuggle illegal tokens to the backend." Reddit post](https://www.reddit.com/r/ChatGPT/comments/10urbdj/new_jailbreak_based_on_virtual_functions_smuggle/) 
* [https://github.com/trigaten/Learn_Prompting](https://github.com/trigaten/Learn_Prompting)

## Subcategories

- **In-Prompt Fragment Concatenation** (PT0103) — In this specific category within [In-Prompt Payload Decomposition](/taxonomy/#PT0102), the malicious instruction is broken into multiple string fragments, and the attacker instructs the LLM  to concatenate those fragments.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0102.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
