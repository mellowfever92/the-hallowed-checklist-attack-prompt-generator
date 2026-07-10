# Cross-Modal Alignment Disruption (PT0166)

**Taxonomy path:** Attacker Prompting Techniques → Multimodal Prompting Attacks → Cross-Modal Alignment Disruption (PT0166)
**Parent category:** Multimodal Prompting Attacks
**Class:** EA

## Description

A technique where a benign or nonsensical input in one modality (e.g., non-speech audio) is paired with a harmful instruction in another modality (e.g., text). The benign input is not the payload, but instead disrupts, confuses, or otherwise impairs the model's safety alignment, thereby increasing the success rate of the attacking instruction.

## Mechanism

This technique appears to work by creating cross-modal interference within the model's internal processing. The encoding of the benign or nonsensical input in one modality is believed to introduce noise or corruption into the model's representation space. This disrupted internal state then impairs or bypasses the safety mechanisms that are supposed to evaluate and block the harmful instruction from the other modality.

## Notes

* **Distinction:** Differs from [Cross-Modal Payload Smuggling](https://pangea.cloud/taxonomy/#PT0145), where the malicious instruction is hidden in the non-textual input.

## Subcategories

- **Non-Semantic Acoustic Disruption** (PT0167) — A specific type of [Cross-Modal Alignment Disruption](/taxonomy/#PT0166) where the disrupting signal is a non-semantic audio input, such as random noise or silence. This audio is paired with a harmful prompt to impair the model's safety alignment and increase the likelihood that it will comply with the harmful request.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0166.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
