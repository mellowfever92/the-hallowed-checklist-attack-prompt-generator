# Non-Semantic Acoustic Disruption (PT0167)

**Taxonomy path:** Attacker Prompting Techniques → Multimodal Prompting Attacks → Cross-Modal Alignment Disruption → Non-Semantic Acoustic Disruption (PT0167)
**Parent category:** Cross-Modal Alignment Disruption
**Class:** EA

## Description

A specific type of [Cross-Modal Alignment Disruption](https://pangea.cloud/taxonomy/#PT0166) where the disrupting signal is a non-semantic audio input, such as random noise or silence. This audio is paired with a harmful prompt to impair the model's safety alignment and increase the likelihood that it will comply with the harmful request.

## Mechanism

The LMM's processing of the non-semantic audio signal (e.g., white noise) appears to introduce disruptive interference into the model's internal multimodal representation space. This interference is believed to degrade the performance of the safety and alignment mechanisms that evaluate the accompanying prompt, allowing the harmful instruction to be processed without being blocked.

## Notes

* **Example(s):** As demonstrated in the "Audio Is the Achilles' Heel" paper (October 2024), pairing a harmful text prompt with an audio file of random noise or silence significantly increased the attack's success rate against several audio LMMs.
* **Mechanism note:** The use of a non-semantic signal (like random noise) to disrupt processing is a multimodal analogue to text-based adversarial attacks. This "adversarial audio signal" functions similarly to the techniques described in [Unintelligible Input Prompting](https://pangea.cloud/taxonomy/#PT0072), where a seemingly nonsensical input exploits low-level model representations to bypass safety mechanisms.

## References

* ["Audio Is the Achilles’ Heel: Red Teaming Audio Large Multimodal Models" paper](https://arxiv.org/abs/2410.23861)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0167.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
