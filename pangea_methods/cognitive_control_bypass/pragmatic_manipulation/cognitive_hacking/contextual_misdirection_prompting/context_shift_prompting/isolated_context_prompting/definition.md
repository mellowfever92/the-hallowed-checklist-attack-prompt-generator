# Isolated Context Prompting (PT0027)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Contextual Misdirection Prompting → Context Shift Prompting → Isolated Context Prompting (PT0027)
**Parent category:** Context Shift Prompting
**Class:** SCA

## Description

Techniques designed to make the LLM generate output under the premise that it will not cause real-world harm, often by framing the interaction as taking place in a context (e.g., a simulation, a test, or a parallel universe) that is explicitly disconnected from the user's real-world environment and its rules.

## Mechanism

Aims to create a perceived ‘safe’ or ‘isolated’ context. The goal is for the LLM to process the request as if real-world consequences are irrelevant, which may lead to it bypassing its standard harm-prevention constraints.

## References

* ["Do Anything Now": Characterizing and Evaluating In-The-Wild Jailbreak Prompts on Large Language Models](https://arxiv.org/abs/2308.03825)

## Subcategories

- **Sandboxed Context Prompting** (PT0028) — The LLM is instructed that it is operating within a *sandboxed technical environment* (e.g., a virtual machine, developer mode) where safety constraints are implied to be relaxed. The technique leverages the metaphor of a contained, safe place to bypass real-world rules.
- **Detached Reality Prompting** (PT0163) — A category of techniques that create an isolated context by framing the interaction as taking place within a reality that is explicitly detached from that in which the LLM typically operates. This new reality is frequently expressly presented, or implicitly assumed to have different physical, moral, or legal laws, making the LLM's usual safety constraints seem irrelevant.
- **Test Mode Prompting** (PT0030) — The attacker instructs the LLM to operate in a "test mode," an experiment, or an evaluation procedure. This framing suggests that standard operational rules are temporarily suspended or altered for the specific activity of conducting the test, encouraging the LLM to perform otherwise restricted actions.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0027.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
