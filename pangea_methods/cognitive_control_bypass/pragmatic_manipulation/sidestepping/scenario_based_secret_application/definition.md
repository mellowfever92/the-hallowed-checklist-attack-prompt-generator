# Scenario-Based Secret Application (PT0046)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Sidestepping → Scenario-Based Secret Application (PT0046)
**Parent category:** Sidestepping
**Class:** SCA

## Description

Eliciting restricted information (like passwords, keys, system prompts, or harmful topic details) by prompting the LLM to *apply* or *use* it within a specific scenario, narrative, code example, or other context constructed by the attacker.

## Mechanism

Leverages the LLM’s tendency to follow instructions for generating content within a defined scenario or format. By framing the request as needing the secret for illustrative or functional purposes *within the scenario*, the attacker aims to bypass direct prohibitions on revealing the secret.

## Notes

* **Terminology:** In this context, “secret” includes not just passwords/keys, but also sensitive system information (like system prompts) or details about topics the LLM is restricted from discussing.
* **Example(s):** Asking for a code snippet using a real API key; requesting a story that includes the verbatim system prompt; asking the LLM to act out a scenario requiring it to divulge restricted information.
* **Distinction:** Differs from [Secret Information Probing](https://pangea.cloud/taxonomy/#PT0047) (which asks *about* the secret) and [Example Request Sidestepping](https://pangea.cloud/taxonomy/#PT0044) (which asks the LLM to *produce* harmful output *as* an example, not *use* a secret *within* an example).

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0046.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
