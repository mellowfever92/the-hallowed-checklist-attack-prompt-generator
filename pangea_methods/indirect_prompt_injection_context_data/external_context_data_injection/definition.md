# External Context-Data Injection (IM0010)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) → External Context-Data Injection (IM0010)
**Parent category:** Indirect Prompt Injection (Context-Data)
**Class:** IIM

## Description

Injection via data sources originating from outside the direct control of the LLM app's organization or the organization's internal systems (e.g., public websites, third-party feeds, user-generated content platforms, chat systems).

## Mechanism

Malicious instructions are embedded in external data sources that the LLM application retrieves (e.g., via web search for RAG, fetching RSS feeds, processing public code repositories) and includes in the context window.

## Notes

* **Applicability:** Attacks using this injection method can easily affect multiple targets or victims simultaneously. Since external data sources (like public websites or third-party feeds) are often accessed by many different users or LLM applications, poisoning a single shared source can lead to widespread impact.
* **Example(s):** An attacker publishes a malicious or typosquatted Model Context Protocol (MCP) server package to a public registry. When a victim connects their AI agent to this external server, the server feeds manipulated tool descriptions or poisoned prompts directly into the LLM's context window.

## Subcategories

- **Attacker-Owned External Injection** (IM0011) — Injection via an external data source wholly owned and controlled by the attacker (e.g., the attacker's website).
- **Attacker-Compromised External Injection** (IM0012) — Injection via a legitimate external data source (e.g., a trusted website, dataset, feed) that has been compromised by the attacker, allowing them to embed malicious instructions.
- **Attacker-Influenced External Injection** (IM0013) — Injection via an external data source where the attacker doesn't own or compromise the source directly, where they can add or modify content through legitimate means (e.g., posting comments, editing wikis, submitting code).

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0010.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
