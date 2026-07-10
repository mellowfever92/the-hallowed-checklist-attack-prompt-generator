# Compromised-Ingestion-Process Injection (IM0014)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) → Compromised-Ingestion-Process Injection (IM0014)
**Parent category:** Indirect Prompt Injection (Context-Data)
**Class:** IIM

## Description

Malicious instructions are introduced via the application's process for ingesting and preparing context data (from any source), where that ingestion process is compromised. The original data source would often be entirely benign.

## Mechanism

Exploits vulnerabilities in the data pipeline that feeds the LLM’s context window. An attacker compromises a component such as the RAG pipeline, ETL process, or data parsing/chunking logic to insert malicious instructions or cause benign data to be misinterpreted as instructions.

## Notes

* **Mechanism focus:** The vulnerability lies in the ingestion *process*, not the original data source itself.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0014.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
