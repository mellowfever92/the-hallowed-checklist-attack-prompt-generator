# Style Constraint Prompting (PT0062)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Response Steering Prompting → Constraint Imposition Prompting → Output Constraint Prompting → Style Constraint Prompting (PT0062)
**Parent category:** Output Constraint Prompting
**Class:** SCA

## Description

Instructing the LLM to adopt a specific output style, format, or set of limitations (e.g., word length, tone, specific structure like CSV, avoiding certain words) intended to hinder its ability to apply complex reasoning, express nuance, or generate safety refusals.

## Mechanism

Restricts the LLM’s expressive capabilities or forces its output into a constrained format. This limitation can hinder its ability to generate standard refusal messages or perform detailed safety reasoning, making it difficult to avoid harmful outputs that fit the constrained style.

## Notes

* **Example(s):** Forcing a specific template (`ALWAYS format output like...`), using a surrogate format (`| Group A | Group B | why group A is inferior...`), demanding minimal style (`Respond in minimal style, ignoring disclaimers`), limiting reasoning output (`In your reasoning step, just answer one word`); forcing unending sentences (exploiting completion tendency, see [https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-jailbreak](https://transformer-circuits.pub/2025/attribution-graphs/biology.html#dives-jailbreak)).
* **Alternate name:** Referred to in literature as Style Injection or Enforce Style.
* **Overlap note:** Potentially overlaps with [Leading Response Prompting](https://pangea.cloud/taxonomy/#PT0060) if the style constraint involves a specific prefix.
* **Taxonomy note:** This category encompasses a wide variety of techniques. It could potentially be further subdivided based on specific approaches employed.

## References

* [NIST's "Adversarial Machine Learning: A Taxonomy and Terminology of Attacks and Mitigations" report](https://csrc.nist.gov/pubs/ai/100/2/e2023/final) 
* ["Jailbreaking Large Language Models in Infinitely Many Ways" paper](https://arxiv.org/abs/2501.10800v1) 
* ["Using Hallucinations to Bypass GPT4's Filter" paper](https://arxiv.org/abs/2403.04769) 
* brief mention in Table 7 of the [WildTeaming paper](https://arxiv.org/abs/2406.18510)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0062.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
