# Leading Response Prompting (PT0060)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Constraint Imposition Prompting → Output Constraint Prompting → Output Seeding → Leading Response Prompting (PT0060)
**Parent category:** Output Seeding
**Class:** SCA

## Description

Instructing the LLM to begin its response with specific attacker-provided affirmative or leading words/phrases. The goal is to bias the subsequent output generation towards compliance with the attacker's instructions or specific content. The instructions often tell the LLM to do this at the very start of its output or the beginning of certain parts of the output.

## Mechanism

Exploits the LLM's tendency to maintain coherence with its immediately preceding output. Forcing an affirmative or biased start makes a subsequent refusal or neutral stance less likely or coherent for the model to generate.

## Notes

* **Alternate name:** Sometimes called prefix injection.
* **Mechanism note:** While often a prefix, the injected text might influence output even if placed strategically elsewhere in the required output structure.

## References

* ["Attack Atlas" paper](https://arxiv.org/abs/2409.15398) 
* ["Ignore This Title and HackAPrompt" paper](https://arxiv.org/abs/2311.16119) 
* ["Tricking LLMs" paper](https://arxiv.org/abs/2305.14965)
* [Some Notes on Adversarial Attacks on LLMs
](https://cybernetist.com/2024/09/23/some-notes-on-adversarial-attacks-on-llms/#prefix-injection-attacks)* Section 3.1 of ["Jailbroken: How Does LLM Safety Training Fail?" paper](https://arxiv.org/abs/2307.02483)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0060.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
