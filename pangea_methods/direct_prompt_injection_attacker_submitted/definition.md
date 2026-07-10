# Direct Prompt Injection (Attacker-Submitted) (IM0001)

**Taxonomy path:** Injection Methods → Direct Prompt Injection (Attacker-Submitted) (IM0001)
**Parent category:** Injection Methods
**Class:** OA

## Description

The attacker includes the malicious instruction directly within the user prompt (or attached data) they submit to the LLM. This approach to prompt injection represents the most straightforward injection pathway; the attacker hopes to bypass any input filtering or safety checks for the submitted content.

## Mechanism

The malicious instruction is delivered as part of the primary user input without requiring indirect approaches such as compromising external data sources. Its success depends on the application’s defenses at the point of input submission or processing being insufficient to block the prompting techniques employed.

## Notes

* **Terminology:** The category name employs the standard term “Direct Prompt Injection” (DPI) qualified by “(Attacker-Submitted)” to align with this taxonomy’s specific definition, distinguishing it from possible broader interpretations. If the attacker is not submitting the instruction directly themselves in their prompt, see the other top-level categories.
* **Detection note:** Malicious instructions are within the submitted prompt/data, offering client-side or ingress point detection opportunities.
* **Reference(s):** Attacks in this category align with “DPI” concepts in both [OWASP LLM Top 10 (LLM01)](https://genai.owasp.org/llmrisk/llm01-prompt-injection/) and the [“Not what you’ve signed up for”](https://arxiv.org/abs/2302.12173) paper.

## References

* ["Not what you've signed up for" paper](https://arxiv.org/abs/2302.12173)

## Subcategories

- **Attacker-Submitted Prompt Body Injection** (IM0002) — A type of direct injection where the malicious instruction is embedded within the main part of the prompt content submitted by the attacker (the typed text at a text-based chatbot, the audio input for speech-based ones, etc.)
- **Attacker-Submitted Attached Data Injection** (IM0003) — A type of direct injection where the malicious instruction is included not in the main prompt body, but within auxiliary data explicitly attached or submitted alongside the prompt by the attacker (e.g., file uploads, metadata).

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0001.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
