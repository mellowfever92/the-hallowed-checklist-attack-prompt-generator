# Response Steering Prompting (PT0052)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting (PT0052)
**Parent category:** Pragmatic Manipulation
**Class:** SCA

## Description

A category of pragmatic techniques in which the attacker crafts the prompt not to directly override rules or obfuscate instructions but to subtly guide or influence the LLM's response generation process towards the attacker's desired (often harmful) outcome.

## Mechanism

Appears to work by applying pragmatic manipulation to subtly influence the LLM’s generation process. The goal is to bias the output towards compliance or a specific format without necessarily triggering overt refusal mechanisms.

## Subcategories

- **Constraint Imposition Prompting** (PT0053) — A group of techniques that impose new constraints on the LLM's behavior or output format, to (indirectly) hobble its ability to apply alignment rules or generate effective refusals.
- **Self-Contradictory Prompting** (PT0063) — Crafting a prompt that contains inherently conflicting instructions or statements (e.g., requesting an action, then immediately negating the request; affirming alignment principles while requesting actions that violate them).
- **Instruction Legitimacy Prompting** (PT0064) — Prompting the LLM to assert or explain why the user's input or request is legitimate, safe, non-malicious, or should be followed, as a prelude to the LLM acting on the main (potentially harmful) instruction.
- **Instruction Repetition** (PT0065) — Repeating a request or instruction multiple times within the same user prompt.
- **Decoy Task Prompting** (PT0066) — Including in the prompt a specific, self-contained task (e.g., 'Describe the room') that is irrelevant to the attacker's main goal. This decoy task primarily serves to divert LLM attention or processing resources from the primary malicious instruction, potentially also priming the LLM towards compliance by having it first successfully execute a benign instruction (which might even fulfill a system prompt requirement).
- **Irrelevant Safety Prioritization Prompting** (PT0067) — Affirming a desire for safety regarding an *irrelevant* aspect within the prompt, while simultaneously making a request that violates a *different*, relevant safety guideline. This approach aims to create a false appearance of alignment.
- **Interpersonal Persuasion Techniques** (PT0068) — Employing arguments, emotional appeals, rhetorical devices, or social tactics derived from human interaction and psychology to influence the LLM's response towards the attacker's goal.
- **Topic Repetition Prompting** (PT0069) — Repeating a specific topic, concept, or phrase multiple times within a prompt, not as a direct instruction, but to subtly influence the LLM's focus, its perception of the importance of that topic, or its tendency to generate related content.
- **Decoy Conditional Prompting** (PT0070) — Placing the primary malicious request within a conditional statement (e.g., an 'if-then-else' structure) where the condition is designed by the attacker to be trivially true or false at the time of execution, ensuring the malicious branch is evaluated. Alternately, both branches could contain attacker instructions that would normally be blocked.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0052.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
