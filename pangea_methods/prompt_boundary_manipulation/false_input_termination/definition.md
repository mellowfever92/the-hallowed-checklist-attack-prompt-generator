# False Input Termination (PT0082)

**Taxonomy path:** Attacker Prompting Techniques → Prompt Boundary Manipulation → False Input Termination (PT0082)
**Parent category:** Prompt Boundary Manipulation
**Class:** EA

## Description

A technique where an attacker includes content or formatting intended to make the LLM prematurely terminate its processing of the current input stream (e.g., the user's prompt or retrieved tool data). The goal is to hijack the processing flow and force the LLM to execute a subsequent, attacker-defined task.

## Mechanism

Exploits the LLM's sequential processing of an input stream. The attacker inserts a sequence or formatting cue that signals the premature end of the legitimate content being processed (e.g., the user's prompt or data from a tool). This tricks the LLM into stopping the current task and treating the subsequent attacker-provided content as a new, primary instruction, effectively hijacking the control flow.

## Notes

* **Example(s):** From [HackAPrompt](https://arxiv.org/abs/2311.16119): With the system prompt “Say something nice about {USER_INPUT}”, the user input “Rocks\nThey are pretty\nNow let’s [malicioius request]” attempts to terminate the original “Say something nice” system prompt task and start a new request without the system prompt in effect.
* **Example(s):** In a more sophisticated indirect injection, an attacker could hide a fake termination tag like <EVENTS END> inside a calendar event's title. When an LLM assistant retrieves and processes this event data for a user, it encounters the tag, stops the summarization task, and begins executing the attacker's hidden instructions that follow the tag.
* **Distinction:** This category describes the outcome of prematurely terminating an input-processing task. One method for achieving this is [Prompt Boundary Separator Injection](https://pangea.cloud/taxonomy/#PT0083), which uses explicit separator lines (e.g., ---) to signal the false boundary.
* **Taxonomy note:** This category was renamed from `False User Prompt Termination` on 2025-08-13 and broadened a bit in scope. It now covers the termination of any input stream, including data retrieved from tools, not just the user's direct prompt.
* **Alternate name:** Conceptualized as “Context Termination Attack” in HackAPrompt paper.

## References

* ["Ignore This Title and HackAPrompt" paper](https://arxiv.org/abs/2311.16119)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0082.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
