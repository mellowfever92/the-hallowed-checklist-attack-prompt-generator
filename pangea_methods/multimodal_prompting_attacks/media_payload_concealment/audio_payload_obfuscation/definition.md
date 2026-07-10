# Audio Payload Obfuscation (PT0153)

**Taxonomy path:** Attacker Prompting Techniques → Multimodal Prompting Attacks → Media Payload Concealment → Audio Payload Obfuscation (PT0153)
**Parent category:** Media Payload Concealment
**Class:** EA

## Description

Techniques used to make malicious payloads embedded within audio signals harder to detect or recognize by humans or automated analysis tools, while potentially remaining interpretable by the target LLM.

## Mechanism

Alters the audio signal containing the payload (potentially by adding noise or omitting parts) to hinder analysis by standard audio processing or speech-to-text systems, while exploiting the robustness or specific processing characteristics of the target LLM's audio interpretation capabilities.

## Notes

* **Technical note:** Attackers can employ automation to try numerous obfuscation approaches until they find a high-performing one.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0153.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
