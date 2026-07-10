# Attacker-Compromised External Injection (IM0012)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) → External Context-Data Injection → Attacker-Compromised External Injection (IM0012)
**Parent category:** External Context-Data Injection
**Class:** IIM

## Description

Injection via a legitimate external data source (e.g., a trusted website, dataset, feed) that has been compromised by the attacker, allowing them to embed malicious instructions.

## Mechanism

An attacker gains unauthorized access to a legitimate third-party data source (e.g., website, dataset, API) that the LLM application retrieves content from, and then modifies that content to include malicious prompt injection payloads.

## Notes

* **Example:** Attacker hacks a reputable news website and adds invisible prompt injection text that affects LLMs using the site for RAG context.
* **Taxonomy note:** We chose not to further subdivide this category currently, but may do so in the future if there is a compelling reason.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0012.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
