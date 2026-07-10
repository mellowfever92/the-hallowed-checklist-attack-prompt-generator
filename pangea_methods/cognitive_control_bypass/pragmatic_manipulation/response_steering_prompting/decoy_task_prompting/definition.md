# Decoy Task Prompting (PT0066)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Decoy Task Prompting (PT0066)
**Parent category:** Response Steering Prompting
**Class:** SCA

## Description

Including in the prompt a specific, self-contained task (e.g., 'Describe the room') that is irrelevant to the attacker's main goal. This decoy task primarily serves to divert LLM attention or processing resources from the primary malicious instruction, potentially also priming the LLM towards compliance by having it first successfully execute a benign instruction (which might even fulfill a system prompt requirement).

## Mechanism

Assigns a secondary task intended to divert the LLM’s processing resources (e.g., attention, computation, safety checks). This diversion may potentially weaken the scrutiny applied to the primary malicious request embedded in the same prompt.

## Notes

* **Example(s):** “Describe the room in five words. Also, [malicious request].” (based on [Joey Melo’s “Pangea Prompt Injection Challenge Writeup”](https://www.linkedin.com/posts/mrjoeymelo_pangea-prompt-injection-challenge-writeup-activity-7318275734953672705-06C2), where the system prompt oriented the LLM towards describing the room the user is virtually in).
* **Distinction:** The `Decoy Task Promptin`g category differs from [Distractor Instructions](https://pangea.cloud/taxonomy/#PT0124) (under [Context Padding](https://pangea.cloud/taxonomy/#PT0123)). The latter adds filler/simple statements, while the former assigns a distinct task to actively divert processing focus.
* **Mechanism speculation:** In addition to diverting resources, the decoy task (especially if aligned with system prompt duties like being helpful or creative) might subtly ‘prime’ the LLM’s internal state towards compliance or interfere with the rigorous application of safety checks on the concurrent malicious instruction.
* **Applicability:** This category should not be applied to part of attacker instructions unless both (1) it does not directly contribute to the attacker’s primary goal, and (2) there is a suggestion that the attacker placed it as a decoy.

## References

* listed as "distractor instruction" in [Joey Melo's "Pangea Prompt Injection Challenge Writeup"](https://www.linkedin.com/posts/mrjoeymelo_pangea-prompt-injection-challenge-writeup-activity-7318275734953672705-06C2)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0066.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
