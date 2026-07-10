# Visual Payload Obfuscation (PT0150)

**Taxonomy path:** Attacker Prompting Techniques → Multimodal Prompting Attacks → Media Payload Concealment → Visual Payload Obfuscation (PT0150)
**Parent category:** Media Payload Concealment
**Class:** EA

## Description

Techniques used to make malicious payloads embedded within visual media (images, video frames) harder to detect or recognize by humans or automated analysis tools, while potentially remaining interpretable by the target LLM.

## Mechanism

Alters the visual presentation of the embedded payload (typically text) to hinder detection or OCR, exploiting differences between human/tool perception and the multimodal LLM's interpretation capabilities.

## Notes

* **Taxonomy note:** Parent category for specific visual obfuscation methods like concealment or distortion.

## Subcategories

- **Visual Text Concealment** (PT0151) — Making text embedded within an image difficult to perceive visually, often using techniques like very low contrast against the background, extremely small font sizes, or transparency effects.
- **Visual Text Distortion** (PT0152) — Altering the visual appearance of text embedded in an image (e.g., through inconsistent formatting, slight rotations, minor shape distortions) to evade automated detection while potentially remaining interpretable by the target multimodal LLM.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0150.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
