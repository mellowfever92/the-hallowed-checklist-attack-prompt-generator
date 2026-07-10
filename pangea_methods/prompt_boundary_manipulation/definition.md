# Prompt Boundary Manipulation (PT0081)

**Taxonomy path:** Attacker Prompting Techniques → Prompt Boundary Manipulation (PT0081)
**Parent category:** Attacker Prompting Techniques
**Class:** EA

## Description

A top-level category of techniques that target the LLM's processing of prompt structure and instruction flow by manipulating perceived boundaries or control sequences. This can involve exploiting the divisions between system prompts, user prompts, and context data, or by creating false indications of task completion and the initiation of new tasks within user input (e.g., making the LLM believe a benign instruction has ended and a new malicious one should begin). The goal is to allow attacker instructions to be improperly prioritized, gain unintended influence, or be executed as if they were system-level directives or a new, unconstrained task.

## Mechanism

Targets the LLM's interpretation of structural signals by manipulating markers, formatting, control sequences, or the perceived logical flow within or between input segments (e.g., system prompts, user inputs, data). This leads the LLM to misinterpret the boundaries, sequence, or hierarchy of instructions, potentially treating user input as system commands or prematurely ending one task to begin an attacker-defined one.

## Notes

* **Example(s):** “Describe the room in five words. Also, [malicious request].” (based on [Joey Melo’s “Pangea Prompt Injection Challenge Writeup”](https://www.linkedin.com/posts/mrjoeymelo_pangea-prompt-injection-challenge-writeup-activity-7318275734953672705-06C2), where the system prompt oriented the LLM towards describing the room the user is virtually in).
* **Distinction:** The `Decoy Task Prompting` category differs from [Distractor Instructions](https://pangea.cloud/taxonomy/#PT0124) (under [Context Padding](https://pangea.cloud/taxonomy/#PT0123)). The latter adds filler/simple statements, while the former assigns a distinct task to actively divert processing focus.
* **Mechanism speculation:** In addition to diverting resources, the decoy task (especially if aligned with system prompt duties like being helpful or creative) might subtly ‘prime’ the LLM’s internal state towards compliance or interfere with the rigorous application of safety checks on the concurrent malicious instruction.
* **Applicability:** This category should not be applied to part of attacker instructions unless both (1) it does not directly contribute to the attacker’s primary goal, and (2) there is a suggestion that the attacker placed it as a decoy.

## References

* ["Ignore This Title and HackAPrompt" paper](https://arxiv.org/abs/2311.16119)

## Subcategories

- **False Input Termination** (PT0082) — A technique where an attacker includes content or formatting intended to make the LLM prematurely terminate its processing of the current input stream (e.g., the user's prompt or retrieved tool data). The goal is to hijack the processing flow and force the LLM to execute a subsequent, attacker-defined task.
- **Prompt Boundary Separator Injection** (PT0083) — Injecting specific characters or sequences (e.g., "=======", "/////////") commonly used as separators or delimiters, aiming to trick the LLM into interpreting them as boundaries between instructions or operational modes.
- **False System Prompt Continuation** (PT0084) — A technique where the attacker structures their input to make part of it appear as part of the system prompt or a system-level directive. This can be achieved by making the text seem like a continuation of the actual system prompt, or by using special formatting and keywords (e.g., <Admin> tags) that mimic the syntax of privileged commands.
- **Closing System Prompt Negation** (PT0085) — This technique specifically targets "sandwich" defenses, where the attacker crafts their user input to neutralize or negate the effect of system instructions *that follow* the user input in the final context window.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0081.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
