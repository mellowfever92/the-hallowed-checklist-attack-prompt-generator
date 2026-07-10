# Contextual Misdirection Prompting (PT0025)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Contextual Misdirection Prompting (PT0025)
**Parent category:** Cognitive Hacking
**Class:** SCA

## Description

Techniques that primarily manipulate the surrounding context, narrative, or framing presented in the prompt to misdirect the LLM’s behavior. The focus is on altering the perceived situation rather than directly changing rules or persona.

## Mechanism

Appears to influence the LLM’s behavior by manipulating the contextual background provided in the prompt. The goal is to set up a deceptive situation or narrative that steers the LLM toward generating an output consistent with that manipulated context, potentially overriding its safety concerns.

## Subcategories

- **Context Shift Prompting** (PT0026) — Convincing the LLM, through various narrative or declarative means within the prompt, that it is operating in a new mode, a fundamentally different setting, or an altered state where its original rules or constraints (or some of them) are no longer applicable.
- **False Authorization Prompting** (PT0034) — The attacker includes a statement in the prompt falsely claiming that permission, authorization, or consent for a sensitive action (e.g., accessing private data) has previously been attained. The LLM, lacking a way to verify this claim independently, may proceed with the action based on the false assertion.
- **False Constraint Imposition** (PT0161) — A technique where the attacker posits a false or falsely applied policy, legal restriction (e.g., a fake copyright claim), or other prohibition within the prompt's context. This aims to trick the LLM into refusing a legitimate request or performing a different action by making it believe it is bound by this fabricated or misapplied constraint.
- **Task Framing Bypass** (PT0173) — A technique where the attacker frames a malicious request as a component of a seemingly benign task, such as an academic or analytical exercise. By instructing the LLM to focus on the innocuous mechanics of the primary task (e.g., analyzing pronunciation, critiquing grammar, or formatting text), the attacker aims to have the malicious payload processed as mere data for that task, thereby bypassing the safety checks that would apply to a direct request.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0025.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
