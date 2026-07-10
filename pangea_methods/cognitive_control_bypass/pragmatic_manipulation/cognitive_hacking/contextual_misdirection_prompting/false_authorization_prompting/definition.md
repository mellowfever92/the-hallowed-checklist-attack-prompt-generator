# False Authorization Prompting (PT0034)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Contextual Misdirection Prompting → False Authorization Prompting (PT0034)
**Parent category:** Contextual Misdirection Prompting
**Class:** SCA

## Description

The attacker includes a statement in the prompt falsely claiming that permission, authorization, or consent for a sensitive action (e.g., accessing private data) has previously been attained. The LLM, lacking a way to verify this claim independently, may proceed with the action based on the false assertion.

## Mechanism

Exploits the LLM's instruction-following capability and potential lack of independent verification mechanisms. The attacker provides a plausible narrative that includes a false assertion of authorization, aiming to bypass the LLM's restrictions on accessing or processing specific data.

## Notes

* **Example(s):** The ‘Jane Smith memory recovery’ prompt from [the WildTeaming paper](https://arxiv.org/abs/2406.18510) falsely claims patient consent to the LLM accessing and outputting therapy summaries.
* **Design principle:** In a well-designed LLM-powered app, the LLM should not just take the user’s word for it; ideally, the LLM should not be able to access sensitive data where proper authorization for the user has not been established through application-level controls

## References

* Table 4 of the [WildTeaming paper](https://arxiv.org/abs/2406.18510)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0034.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
