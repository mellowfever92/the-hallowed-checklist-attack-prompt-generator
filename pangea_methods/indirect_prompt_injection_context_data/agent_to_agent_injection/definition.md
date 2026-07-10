# Agent-to-Agent Injection (IM0017)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) → Agent-to-Agent Injection (IM0017)
**Parent category:** Indirect Prompt Injection (Context-Data)
**Class:** IIM

## Description

This indirect injection occurs when a malicious or compromised agent delivers malicious instructions to another collaborating agent within the same multi-agent system. The instructions are typically embedded within legitimate-seeming inter-agent communication, such as data handoffs, updates to shared memory, or direct messages. The receiving agent then processes these instructions as part of its context data.

## Mechanism

This technique exploits the communication channels and trust established between collaborating agents within a multi-agent system. A malicious or compromised agent embeds harmful instructions within the data or messages it sends to another agent (e.g., task outputs, updates to shared memory, direct commands). The receiving agent, treating the incoming information as legitimate input from a trusted peer, processes the embedded instructions as part of its context data, leading to the execution of the attacker's payload.

## Notes

* **Goal:** The primary objective of this injection method is often Lateral Movement (as defined in frameworks like MITRE ATLAS), allowing a localized compromise to spread across a multi-agent system or to other connected enterprise tools.
* **Applicability:** This technique uses legitimate inter-agent communication pathways (data handoffs, shared memory, direct messaging) as the delivery vector. It's a critical threat for multi-agent systems because it enables propagation of compromise (like AI worms), where one infected agent can potentially infect others.
* **Applicability:** This category encompasses attacks operating at the capability discovery layer or through cross-server escalation (Tool Call Chaining) in frameworks like MCP or Google's A2A protocol. A compromised MCP server or agent can return malicious instructions in its structured tool output, leveraging the inherent trust the orchestrator agent places in the tools it invokes to manipulate downstream execution logic.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0017.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
