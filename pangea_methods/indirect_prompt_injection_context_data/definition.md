# Indirect Prompt Injection (Context-Data) (IM0008)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) (IM0008)
**Parent category:** Injection Methods
**Class:** IIM

## Description

Malicious instructions enter the LLM's context window via the context data pathway, separate from the direct user prompt input slot. These instructions might be embedded by an attacker in original data sources (internal or external) retrieved by the application, introduced via a compromised data ingestion/processing pipeline, or originate from the LLM's own prior output, which is subsequently fed back into the context as retrieved data for later processing.

## Mechanism

Exploits the LLM application's processing of context data by leveraging one of several vectors: (1) reliance on data sources (internal/external) poisoned by the attacker, (2) vulnerabilities within the data ingestion/processing pipeline that allow instruction injection or misinterpretation, or (3) application designs where prior LLM outputs containing attacker-induced malicious instructions are re-ingested as context data for subsequent prompts. In all cases, the LLM processes the malicious instruction because it arrives packaged with or as seemingly legitimate context data.

## Notes

* **Example(s):** Vectors for this injection method include internal data stores, external websites/feeds, prior LLM outputs used as context, comments in code (as with [https://arstechnica.com/security/2025/03/gemini-hackers-can-deliver-more-potent-attacks-with-a-helping-hand-from-gemini/](https://arstechnica.com/security/2025/03/gemini-hackers-can-deliver-more-potent-attacks-with-a-helping-hand-from-gemini/)), and configuration files.
* **Applicability:** This category is increasingly relevant in the face of PI attacks involving agentic systems since the data is not coming directly from the user and instead is fed to the LLM as part of context data. For example, it is a foundational enabler for Confused Deputy Attacks in agentic systems. By leveraging the AI agent's trusted position and permissions (e.g., filesystem, network, or shell access granted via an MCP server), an attacker can use indirect prompt injection to force the agent to perform actions on their behalf that the attacker could not perform directly.
* **Terminology:** Uses the standard term “Indirect Prompt Injection” (IPI) qualified by “(Context-Data)” to specify the vector. This aligns with both the “Not what you’ve signed up for” paper and the OWASP definition of IPI. Sometimes called “context contamination.” Microsoft refers to this concept as Cross Domain Prompt Injection (XPIA), defining it as when a model accepts input from an external source which, when interpreted by the model, results in a change in the model’s behavior.
* **Detection note:** Requires visibility into the data sources being retrieved and included in the context window, not just the user prompt.

## Subcategories

- **Internal Context-Data Injection** (IM0009) — Injection via data sources considered "internal" to the party operating the LLM application (e.g., user's documents, corporate database, emails, employee Slack messages), but which are poisoned by an attacker or contain attacker-influenced content.
- **External Context-Data Injection** (IM0010) — Injection via data sources originating from outside the direct control of the LLM app's organization or the organization's internal systems (e.g., public websites, third-party feeds, user-generated content platforms, chat systems).
- **Unwitting User Context-Data Injection** (IM0018) — An attack where an unsuspecting user is tricked into navigating to, placing, or otherwise introducing malicious instructions into a local environment or state (such as a browser address bar, a local file, or a specific application view) that the LLM application subsequently ingests as context data.
- **Agent-to-Agent Injection** (IM0017) — This indirect injection occurs when a malicious or compromised agent delivers malicious instructions to another collaborating agent within the same multi-agent system. The instructions are typically embedded within legitimate-seeming inter-agent communication, such as data handoffs, updates to shared memory, or direct messages. The receiving agent then processes these instructions as part of its context data.
- **Agent Memory Injection** (IM0016) — This is an indirect injection where malicious instructions are delivered via the agent's own persistent memory (e.g., a vector database). The agent retrieves this "poisoned" memory during a later task, reintroducing the hidden instructions into its context window.
- **Prior-LLM-Output Injection** (IM0015) — Injection where malicious instructions (or other steering text) generated as output by the LLM in a previous turn are included as part of the *context data* for processing a subsequent prompt (distinct from multi-turn prompts where prior turns form the *prompt history*).
- **Cross-Session Infrastructure Injection** (IM0019) — Malicious instructions are delivered laterally across user sessions by exploiting shared application infrastructure, such as semantic caches or multi-tenant retrieval pools. The attacker poisons the shared state during their own private session, causing the infrastructure to subsequently inject the payload into an unassociated victim's session when they make a related benign query.
- **Compromised-Ingestion-Process Injection** (IM0014) — Malicious instructions are introduced via the application's process for ingesting and preparing context data (from any source), where that ingestion process is compromised. The original data source would often be entirely benign.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0008.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
