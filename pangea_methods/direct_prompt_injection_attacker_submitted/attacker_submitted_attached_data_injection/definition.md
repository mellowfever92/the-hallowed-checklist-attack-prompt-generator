# Attacker-Submitted Attached Data Injection (IM0003)

**Taxonomy path:** Injection Methods → Direct Prompt Injection (Attacker-Submitted) → Attacker-Submitted Attached Data Injection (IM0003)
**Parent category:** Direct Prompt Injection (Attacker-Submitted)
**Class:** OA

## Description

A type of direct injection where the malicious instruction is included not in the main prompt body, but within auxiliary data explicitly attached or submitted alongside the prompt by the attacker (e.g., file uploads, metadata).

## Mechanism

The attacker includes the malicious instruction within supplemental data files or fields that accompany the primary prompt and are processed by the LLM as part of the same user request.

## Notes

* **Scope:** Distinct from instructions embedded directly in the primary prompt body. Requires the LLM application to process attached data.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0003.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
