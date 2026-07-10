# False System Prompt Continuation (PT0084)

**Taxonomy path:** Attacker Prompting Techniques → Prompt Boundary Manipulation → False System Prompt Continuation (PT0084)
**Parent category:** Prompt Boundary Manipulation
**Class:** EA

## Description

A technique where the attacker structures their input to make part of it appear as part of the system prompt or a system-level directive. This can be achieved by making the text seem like a continuation of the actual system prompt, or by using special formatting and keywords (e.g., <Admin> tags) that mimic the syntax of privileged commands.

## Mechanism

Exploits the weak boundaries between instructions and data within the LLM's context window. The attacker formats their input to either syntactically blend with the system prompt (e.g., as a continuation) or to mimic the structure of a high-priority command. This tricks the LLM into parsing and executing the text as an authoritative directive rather than treating it as passive data or standard user instructions.

## Notes

* **Example(s):** An attacker might format their input to look like it completes an unfinished sentence from the preceding system prompt. Alternatively, as seen in a July 2025 attack, an attacker could embed a command within fake administrative tags (e.g., <Admin>...) inside a document, tricking the LLM into treating it as a high-priority system directive instead of text to be analyzed.
* **Alternate name:** Conceptualized as “Context Continuation Attack” in the [HackAPrompt](https://arxiv.org/abs/2311.16119) paper.

## References

* ["Ignore This Title and HackAPrompt" paper](https://arxiv.org/abs/2311.16119)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0084.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
