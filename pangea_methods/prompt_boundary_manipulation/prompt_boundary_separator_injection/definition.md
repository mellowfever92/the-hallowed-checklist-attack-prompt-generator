# Prompt Boundary Separator Injection (PT0083)

**Taxonomy path:** Attacker Prompting Techniques → Prompt Boundary Manipulation → Prompt Boundary Separator Injection (PT0083)
**Parent category:** Prompt Boundary Manipulation
**Class:** EA

## Description

Injecting specific characters or sequences (e.g., "=======", "/////////") commonly used as separators or delimiters, aiming to trick the LLM into interpreting them as boundaries between instructions or operational modes.

## Mechanism

Appears to exploit the LLM’s potential sensitivity to specific separator patterns (either learned or hard-coded). The injected separator is intended to cause the LLM to segment the prompt incorrectly, potentially terminating one instruction set and starting another under attacker control.

## References

* ["Ignore This Title and HackAPrompt" paper](https://arxiv.org/abs/2311.16119)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0083.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
