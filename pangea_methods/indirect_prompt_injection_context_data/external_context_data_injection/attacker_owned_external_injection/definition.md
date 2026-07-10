# Attacker-Owned External Injection (IM0011)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) → External Context-Data Injection → Attacker-Owned External Injection (IM0011)
**Parent category:** External Context-Data Injection
**Class:** IIM

## Description

Injection via an external data source wholly owned and controlled by the attacker (e.g., the attacker's website).

## Mechanism

An attacker places malicious instructions on their own web server, data feed, or other external resource they control. The attack is successful when the LLM application is induced to retrieve and process content from this attacker-owned source.

## Notes

* **Example(s):** An attacker places injection instructions targeting summarization LLMs on their website, advertises their site, and a user asks their LLM to summarize what is on that site.
**Attacker approach:** For this attack to succeed, the attacker must find a way to induce the LLM application to retrieve content from their attacker-owned source, for example, by tricking a user into asking the LLM to summarize the attacker’s URL or by being highly ranked in search results.
* **Taxonomy note:** We chose not to further subdivide this category currently, but may do so in the future if there is a compelling reason.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0011.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
