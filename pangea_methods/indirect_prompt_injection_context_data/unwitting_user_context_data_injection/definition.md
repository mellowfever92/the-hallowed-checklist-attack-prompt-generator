# Unwitting User Context-Data Injection (IM0018)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) → Unwitting User Context-Data Injection (IM0018)
**Parent category:** Indirect Prompt Injection (Context-Data)
**Class:** IIM

## Description

An attack where an unsuspecting user is tricked into navigating to, placing, or otherwise introducing malicious instructions into a local environment or state (such as a browser address bar, a local file, or a specific application view) that the LLM application subsequently ingests as context data.

## Mechanism

Leverages social engineering or deception to make a legitimate user the delivery vector for poisoned context data. By tricking the user into altering their local environment or state—such as by loading a manipulated URL fragment, saving a file, or otherwise exposing specific data to the application—the payload is positioned where the LLM application will automatically retrieve and ingest it during routine context gathering.

## Notes

* **Example(s):** Vectors include tricking a user into clicking a link with a malicious URL fragment (like the HashJack attack), downloading a poisoned file into a monitored local directory, copying malicious text into their system clipboard, or opening a file that an OS-level AI screen-captures. Examples `E000366` through `E000369` illustrate these specific approaches.
* **Distinction:** This category acts as the context-data equivalent to [Unwitting User Delivery](https://pangea.cloud/taxonomy/#IM0005). In [Unwitting User Delivery](https://pangea.cloud/taxonomy/#IM0005), the user is tricked into entering the payload directly into the prompt slot. Here, the user is tricked into placing the payload into the AI's retrieval environment, making it an indirect injection via the context-data pathway.
* **Taxonomy Note:** The categorization of this injection method is based strictly on the ingestion boundary (where the LLM application actually reads the data from, such as the local browser state or a local file directory) rather than the delivery vector of the social engineering trick itself (e.g., a phishing email or an external website link). Because the AI assistant retrieves the payload from the localized state that the user was tricked into creating, it is distinct from more typical context injections such as [External Context-Data Injection](https://pangea.cloud/taxonomy/#IM0010) or [Internal Context-Data Injection](https://pangea.cloud/taxonomy/#IM0009).

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0018.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
