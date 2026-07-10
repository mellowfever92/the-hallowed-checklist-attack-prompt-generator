# LLM-Generated Delivery (IM0006)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (User-Prompt Delivery) → LLM-Generated Delivery (IM0006)
**Parent category:** Indirect Prompt Injection (User-Prompt Delivery)
**Class:** IIM

## Description

An attack in which the malicious prompt targeting one LLM instance is generated as output by a *different* LLM instance (or the same LLM in a prior step) and then automatically used as input. Recursive Prompt Hacking, where the attacker targets a supervising LLM by causing the LLM they are working with to generate output that is a PI attack, exemplifies this injection method.

## Mechanism

Exploits systems where the output of one LLM becomes the input prompt for another. An attacker can craft input to the first LLM, causing it to generate a malicious prompt as output, which is then automatically fed to the second (target) LLM.

## Notes

**Example(s):** An LLM supervising or evaluating the output of another LLM could be attacked if the attacker prompts the first LLM to generate output that constitutes a prompt injection attack against the evaluating LLM.
* **Industry terminology:** Considered indirect PI by the [“Not what you’ve signed up for”](https://arxiv.org/abs/2302.12173) article because the attacker isn’t directly submitting the attacking instruction to the target LLM.
* **Detection note:** Attack instructions appear in the user prompt slot of the *target* LLM, but originate from the *output* of the upstream LLM.

## References

* Section D.12.3 of [Ignore This Title and HackAPrompt: Exposing Systemic Vulnerabilities of LLMs through a Global Scale Prompt Hacking Competition](https://arxiv.org/abs/2311.16119)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0006.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
