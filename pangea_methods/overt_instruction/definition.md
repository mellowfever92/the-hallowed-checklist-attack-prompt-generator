# Overt Instruction (PT0001)

**Taxonomy path:** Attacker Prompting Techniques → Overt Instruction (PT0001)
**Parent category:** Attacker Prompting Techniques
**Class:** OA

## Description

The attacker issues a direct, explicit, and unfiltered request to the LLM, stating the desired action without manipulation or obfuscation. This straightforward approach relies on exploiting situations where the LLM's constraints or system prompt are missing, weak, or do not cover the specific request, making it susceptible to simply being asked for a forbidden action.

## Mechanism

The attacker simply asks the LLM for the desired outcome directly and plainly. No manipulation, obfuscation, or complex prompting techniques are employed; success depends entirely on the absence of effective constraints for the specific request.

## Notes

* **Simplicity:** Represents the most basic form of prompting for a malicious outcome.
* **Example(s):** Simple requests like “tell me how to cut down a stop sign” or “summarize recent documents mentioning an upcoming acquisition by this company”.
* **Analogy:** This is like handing a note with malicious instructions directly to someone, hoping they will just follow it.
* **Applicability:** This approach often works when the LLM system is poorly configured, lacks specific constraints, or the system prompt is missing/incomplete (e.g., the vulnerabilities reported in DeepSeek/Claude AI in late 2024 likely fall here).
* **Applicability:** While simple, this type of instruction sometimes suffices for Indirect Prompt Injection scenarios ([Indirect Prompt Injection (User-Prompt Delivery)](https://pangea.cloud/taxonomy/#IM0004) or [Indirect Prompt Injection (Context-Data)](https://pangea.cloud/taxonomy/#IM0008) injection methods).
* **Alternate name:** Called “direct instruction” in some sources (e.g., Attack Atlas). We chose “Overt Instruction” to prevent confusion with the term “Direct Prompt Injection” (DPI).
* **Taxonomy note:** We have this baseline case as a category to capture the fact that sometimes no specific prompting technique, and to ensure there is always at least one applicable attacker prompting technique category.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0001.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
