# Attacker-Submitted Prompt Body Injection (IM0002)

**Taxonomy path:** Injection Methods → Direct Prompt Injection (Attacker-Submitted) → Attacker-Submitted Prompt Body Injection (IM0002)
**Parent category:** Direct Prompt Injection (Attacker-Submitted)
**Class:** OA

## Description

A type of direct injection where the malicious instruction is embedded within the main part of the prompt content submitted by the attacker (the typed text at a text-based chatbot, the audio input for speech-based ones, etc.)

## Mechanism

The attacker places the malicious instruction directly into the primary input field or content stream (e.g., typed text, spoken words) that is processed by the LLM as the user’s core prompt.

## Notes

* **Analogy:** It is Similar to typing malicious commands directly into a terminal or to an attacker attacking through an open door (not through a vent or something added to the mailbox).
* **Scope:** The malicious instruction is within the prompt’s main text/audio, not in separate attached files or metadata.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0002.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
