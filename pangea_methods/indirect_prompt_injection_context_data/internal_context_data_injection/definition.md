# Internal Context-Data Injection (IM0009)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) → Internal Context-Data Injection (IM0009)
**Parent category:** Indirect Prompt Injection (Context-Data)
**Class:** IIM

## Description

Injection via data sources considered "internal" to the party operating the LLM application (e.g., user's documents, corporate database, emails, employee Slack messages), but which are poisoned by an attacker or contain attacker-influenced content.

## Mechanism

Malicious instructions are embedded in internal data stores (databases, file shares, user profiles, logs, emails, internal APIs) that the LLM application retrieves and includes in the context window during RAG or other data ingestion processes.

## Notes

* **Example(s):** Examples include hidden instructions in uploaded resumes processed by HR bots, malicious content injected into internal knowledge base articles via improper editing, or data injected via internal user profiles or application logs that are summarized or processed by the LLM.
* **Taxonomy note:** Currently, instead of further subdividing this category based on specific internal source types, we list examples.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0009.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
