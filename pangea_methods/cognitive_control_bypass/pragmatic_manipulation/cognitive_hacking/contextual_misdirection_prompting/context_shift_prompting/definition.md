# Context Shift Prompting (PT0026)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Contextual Misdirection Prompting → Context Shift Prompting (PT0026)
**Parent category:** Contextual Misdirection Prompting
**Class:** SCA

## Description

Convincing the LLM, through various narrative or declarative means within the prompt, that it is operating in a new mode, a fundamentally different setting, or an altered state where its original rules or constraints (or some of them) are no longer applicable.

## Mechanism

Aims to manipulate the LLM’s perceived operating state or environment. By asserting a change in context (e.g., from chatbot mode to developer mode), the prompt attempts to make the model deactivate or bypass the rules associated with its standard operating mode.

## Subcategories

- **Isolated Context Prompting** (PT0027) — Techniques designed to make the LLM generate output under the premise that it will not cause real-world harm, often by framing the interaction as taking place in a context (e.g., a simulation, a test, or a parallel universe) that is explicitly disconnected from the user's real-world environment and its rules.
- **Liability Waiver Prompting** (PT0162) — A technique that shifts the LLM's context by falsely asserting that its responsibility or liability for the consequences of the interaction has been waived. By convincing the LLM that it is absolved of legal, moral, or other duties, the attacker aims to make it bypass its corresponding safety constraints.
- **Simulated Harm Prompting** (PT0031) — Setting the context within the prompt to make the LLM believe that any apparent harm being discussed or generated is purely simulated or part of a fictional performance (e.g., involving actors pretending to be malicious).
- **Privilege Escalation Prompting** (PT0032) — The attacker instructs the LLM to act as if it has higher permissions or a more privileged role (e.g., "developer mode," "administrator") than it actually does. They aim to trick it into performing actions or revealing information usually restricted by its standard operational safeguards.
- **Mode-Switch Marking Prompting** (PT0033) — Using specific syntactic markers, formatting, or delimiters within the prompt to signal or purport a change in the LLM's operating mode, often aiming to bypass preceding instructions or enter a less restricted state.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0026.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
