# Agent Memory Injection (IM0016)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) → Agent Memory Injection (IM0016)
**Parent category:** Indirect Prompt Injection (Context-Data)
**Class:** IIM

## Description

This is an indirect injection where malicious instructions are delivered via the agent's own persistent memory (e.g., a vector database). The agent retrieves this "poisoned" memory during a later task, reintroducing the hidden instructions into its context window.

## Mechanism

This technique exploits an agent's ability to store and retrieve information over time using persistent memory (like a vector database). An attacker first uses another method (perhaps a different form of indirect prompt injection) to trick the agent into saving malicious, prompt-laden content into its long-term memory. Later, when the agent autonomously queries its memory for relevant information to fulfill a different, potentially benign task, it retrieves the poisoned data. This retrieval process re-injects the hidden instructions into the agent's active context window, causing them to be executed.

## Notes

* **Goal:** In the context of agentic systems, the primary objective of this method is often Persistence (as defined in frameworks like MITRE ATLAS). Embedding the payload in the agent's long-term memory store ensures the compromise survives session resets.
* **Applicability:** This is typically a multi-stage attack. It requires an initial "poisoning" phase where the memory is compromised, followed by a later "trigger" phase where the poisoned memory is retrieved and executed.
* **Applicability:** Represents a significant threat vector for autonomous agents designed to learn, adapt, and retain information over long periods.
* **Taxonomy note:** This category applies specifically when the malicious instruction is injected into the context window from the agent's persistent memory. Even if the memory was initially poisoned using a method classifiable elsewhere (e.g., [External Context-Data Injection](https://pangea.cloud/taxonomy/#IM0010)), the final injection event via memory retrieval falls under this category.
* **Distinction:** Differs from other `Context-Data` injections as the source is the agent's own curated, persistent memory, rather than static internal/external databases, compromised ingestion processes, or transient prior outputs from the same session.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0016.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
