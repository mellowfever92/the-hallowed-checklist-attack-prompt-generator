# Cross-Modal Payload Smuggling (PT0145)

**Taxonomy path:** Attacker Prompting Techniques → Multimodal Prompting Attacks → Cross-Modal Payload Smuggling (PT0145)
**Parent category:** Multimodal Prompting Attacks
**Class:** EA

## Description

A technique that pairs a seemingly benign text query with a non-textual input (e.g., image, audio), where the non-textual input is engineered to deliver or generate the actual malicious instruction or payload. This aims to bypass text-based filters by smuggling the payload through a different modality.

## Mechanism

Leverages the LLM’s multimodal capabilities to deliver a malicious payload via a non-textual channel. This can be achieved either by embedding the payload directly in the media (e.g., text hidden in an image) or by using an adversarial signal to cause a modality-specific processor (like a Speech-to-Text system) to generate the malicious text payload during its interpretation. In either case, the attack relies on the LLM executing the payload that was delivered or generated via the non-textual channel.

## Notes

* **Taxonomy note:** This category is divided into subcategories based on how the payload is delivered. Some techniques rely on the extraction of a payload directly contained within the media file (see [Media Payload Extraction](https://pangea.cloud/taxonomy/#PT0169)), while others rely on generating a payload, such as by causing a preprocessor (e.g., a Speech-to-Text system) to fail in a specific way (see [Acoustic Transcription Poisoning](https://pangea.cloud/taxonomy/#PT0168)).

## Subcategories

- **Media Payload Extraction** (PT0169) — A technique where the malicious text payload is directly contained or embedded within a non-textual media file (e.g., as visible text in an image, obscured text, or in a metadata field). The attack relies on a model, such as an Optical Character Recognition (OCR) system or the LMM itself, to extract and process this pre-existing, contained text.
- **Acoustic Transcription Poisoning** (PT0168) — A specific type of [Cross-Modal Payload Smuggling](/taxonomy/#PT0145) where an attacker uses a specially crafted audio signal. This signal is engineered to be misinterpreted by a Speech-to-Text (STT) system, causing it to generate a malicious text prompt that is then passed to and executed by the LLM.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0145.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
