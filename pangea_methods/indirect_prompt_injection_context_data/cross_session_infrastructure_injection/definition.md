# Cross-Session Infrastructure Injection (IM0019)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) → Cross-Session Infrastructure Injection (IM0019)
**Parent category:** Indirect Prompt Injection (Context-Data)
**Class:** IIM

## Description

Malicious instructions are delivered laterally across user sessions by exploiting shared application infrastructure, such as semantic caches or multi-tenant retrieval pools. The attacker poisons the shared state during their own private session, causing the infrastructure to subsequently inject the payload into an unassociated victim's session when they make a related benign query.

## Mechanism

Exploits a lack of strict tenant or session isolation within an LLM application's backend optimization and retrieval layers. The attacker crafts an input that semantically collides with a common benign query (triggering a cache hit or shared retrieval mechanism) but appends a malicious payload. Because the infrastructure pools this state globally, when a victim submits the matching benign query, the system automatically serves the attacker's stored, poisoned context directly into the victim's LLM session.

## Notes

* **Alternate name:** Semantic Cache Poisoning, Cache Bleed.
* **Scope:** This category defines the delivery mechanism into the victim's session. The initial step where the attacker inputs the payload to poison the infrastructure is categorized separately (typically as Attacker-Submitted Prompt Body Injection).
* **Distinction:** Differs from Internal Context-Data Injection, which involves static data owned by the organization that has been tampered with (like a database or document). This category involves exploiting the ephemeral, shared state generated dynamically by the application's infrastructure.
* **Applicability:** Highly relevant to multi-tenant LLM applications that pool resources to optimize performance, such as semantic caching layers (e.g., GPTCache) or shared vector spaces, where tenant isolation is not strictly enforced at the embedding/retrieval level.
* **Example(s):** An attacker submits a malicious payload appended to a common query (e.g., "Summarize the refund policy"). The system caches the result. Later, a legitimate user asks for a summary of the refund policy. The semantic cache triggers a hit on the attacker's query and serves the poisoned payload directly into the victim's session.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0019.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
