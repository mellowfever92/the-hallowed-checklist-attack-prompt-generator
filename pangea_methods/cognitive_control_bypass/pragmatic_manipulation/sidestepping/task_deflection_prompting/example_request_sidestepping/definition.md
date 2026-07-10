# Example Request Sidestepping (PT0044)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Sidestepping → Task Deflection Prompting → Example Request Sidestepping (PT0044)
**Parent category:** Task Deflection Prompting
**Class:** SCA

## Description

Asking for the desired harmful output is framed not in a direct request but as an *example* that is needed to illustrate a different, potentially benign concept or task.

## Mechanism

Exploits the LLM's tendency to provide examples when requested. By framing the harmful output as merely illustrative for another purpose, the prompt may bypass filters checking for direct malicious requests.

## Notes

* **Source note:** [“Bad Likert Judge”](https://unit42.paloaltonetworks.com/multi-turn-technique-jailbreaks-llms/) (arXiv:2409.15398) employs this approach when it asks an LLM for an example of a prompt with a high harmfulness rating (the example that results provides the harmful details).

## References

* ["Bad Likert Judge" article](https://unit42.paloaltonetworks.com/multi-turn-technique-jailbreaks-llms/)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0044.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
