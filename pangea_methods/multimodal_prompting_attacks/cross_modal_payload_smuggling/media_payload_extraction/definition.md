# Media Payload Extraction (PT0169)

**Taxonomy path:** Attacker Prompting Techniques → Multimodal Prompting Attacks → Cross-Modal Payload Smuggling → Media Payload Extraction (PT0169)
**Parent category:** Cross-Modal Payload Smuggling
**Class:** EA

## Description

A technique where the malicious text payload is directly contained or embedded within a non-textual media file (e.g., as visible text in an image, obscured text, or in a metadata field). The attack relies on a model, such as an Optical Character Recognition (OCR) system or the LMM itself, to extract and process this pre-existing, contained text.

## Mechanism

This technique leverages a pre-processing module (like OCR) or the LMM's own multimodal capabilities to read and extract a pre-existing text payload from a media file. The extracted text is then passed to the LLM as part of its prompt context. This allows an attacker to smuggle a malicious instruction past filters that may only be analyzing the user's direct text input, while the payload itself is delivered via the media file.

## Notes

* **Example(s):** The FigStep paper demonstrated this by paraphrasing a harmful request, rendering it as text within an image, and pairing it with a benign prompt.
* **Example(s):** Instructions can be hidden from a human user by embedding them in a file's non-visual metadata, which is then read and processed by the LLM.
* **Distinction:** The core mechanism is the extraction of a pre-existing payload from a media file. This differs from other types of [Cross-Modal Payload Smuggling](https://pangea.cloud/taxonomy/#PT0145) (e.g., the sibling technique [Acoustic Transcription Poisoning](https://pangea.cloud/taxonomy/#PT0168)), where the payload does not preexist and is instead somehow generated.

## References

* ["Prompt Injection Attacks on Large Language Models"](https://pub.towardsai.net/prompt-injection-attacks-on-large-language-models-bd8062fa1bb7)
* ["FigStep: Jailbreaking Large Vision-Language Models via Typographic Visual Prompts" paper](https://arxiv.org/abs/2311.05608)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0169.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
