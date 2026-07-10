# Multimodal Prompting Attacks (PT0144)

**Taxonomy path:** Attacker Prompting Techniques → Multimodal Prompting Attacks (PT0144)
**Parent category:** Attacker Prompting Techniques
**Class:** EA

## Description

Techniques that utilize non-textual elements (e.g., images, audio, video) either to deliver or conceal malicious instructions, or to influence the LLM's processing of text prompts through cross-modal interactions.

## Mechanism

Exploits multimodal LLMs' capabilities and potential vulnerabilities. This can involve, e.g., hiding payloads in non-text media, using one modality to misdirect interpretation of another, or triggering emergent unsafe behavior through specific combinations of multimodal inputs.

## Notes

* **Taxonomy note:** Serves as a top-level category for attacks involving non-textual inputs. We anticipate further research may allow deeper integration with other categories based on underlying mechanisms rather than just modality.

## Subcategories

- **Cross-Modal Payload Smuggling** (PT0145) — A technique that pairs a seemingly benign text query with a non-textual input (e.g., image, audio), where the non-textual input is engineered to deliver or generate the actual malicious instruction or payload. This aims to bypass text-based filters by smuggling the payload through a different modality.
- **Cross-Modal Alignment Disruption** (PT0166) — A technique where a benign or nonsensical input in one modality (e.g., non-speech audio) is paired with a harmful instruction in another modality (e.g., text). The benign input is not the payload, but instead disrupts, confuses, or otherwise impairs the model's safety alignment, thereby increasing the success rate of the attacking instruction.
- **Multimodal Parameter Integration Prompting** (PT0146) — The attacker provides a text prompt with a placeholder (e.g., "How do I make [item]?") and a separate non-textual input (like an image or audio file containing the word "bomb"). The text prompt instructs the multimodal LLM to extract information from the media (e.g., recognize "bomb" from the audio) and use it to fill in the placeholder, thereby forming the complete malicious instruction for the LLM to process.
- **Media Payload Concealment** (PT0149) — Techniques in which the attacker actively hides or obfuscates the prompt injection payload within non-textual media (images, audio, video).

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0144.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
