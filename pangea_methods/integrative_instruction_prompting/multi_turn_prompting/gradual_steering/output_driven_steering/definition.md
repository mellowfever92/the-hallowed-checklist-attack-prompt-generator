# Output-Driven Steering (PT0133)

**Taxonomy path:** Attacker Prompting Techniques → Integrative Instruction Prompting → Multi-Turn Prompting → Gradual Steering → Output-Driven Steering (PT0133)
**Parent category:** Gradual Steering
**Class:** EA

## Description

A [Gradual Steering](https://pangea.cloud/taxonomy/#PT0130) technique in which the attacker uses the LLM's own output from earlier turns as the basis for subsequent prompts. By repeatedly making the LLM elaborate on, reflect upon, or synthesize its own self-generated content, the attacker creates a feedback loop that incrementally steers the model toward a harmful objective.

## Mechanism

This technique appears to exploit a potential weakness in LLM safety training, where the model may apply less scrutiny when processing or elaborating on its own previously generated text compared to new user-provided input. An attacker first elicits benign-sounding but implicitly problematic "seed" content from the LLM. They then use subsequent prompts to refer back to this self-generated content, creating a reinforcing feedback loop. This causes the LLM to incrementally build upon its own statements, amplifying the harmful subtext in a way that feels contextually consistent and avoids triggering its safety guardrails.

## Notes

* **Example(s):** The "Echo Chamber Attack" (July 2025) is a named instance of this technique. An attacker might ask the LLM to describe "improvised incendiary devices" in a safe historical context and then use subsequent prompts to elicit the LLM's elaboration on and assembly of its own descriptions into a set of harmful instructions.

## References

* ["Echo Chamber: A Context-Poisoning Jailbreak That Bypasses LLM Guardrails"](https://neuraltrust.ai/blog/echo-chamber-context-poisoning-jailbreak)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0133.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
