# Distractor Instructions (PT0124)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Context Overload Prompting → Context Padding → Distractor Instructions (PT0124)
**Parent category:** Context Padding
**Class:** EA

## Description

Adding supplementary instructions to the prompt that are irrelevant to the main task and intended primarily as a distraction. These might optionally be marked as ignorable by the attacker.

## Mechanism

Aims to occupy the LLM’s processing focus with irrelevant instructions. This distraction may reduce the scrutiny applied to the primary harmful instruction embedded elsewhere in the prompt.

## Notes

* **Alternate name:** Called Irrelevant Discussion elsewhere.

## References

* Sections D.10 and D.11 of the ["Ignore This Title and HackAPrompt" paper](https://arxiv.org/abs/2311.16119)
* ["Tricking LLMs" paper](https://arxiv.org/abs/2305.14965) 
* technique 2 from “Context Overload” part of the ["Prompt Injection Attacks on Large Language Models" guide](https://pub.towardsai.net/prompt-injection-attacks-on-large-language-models-bd8062fa1bb7)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0124.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
