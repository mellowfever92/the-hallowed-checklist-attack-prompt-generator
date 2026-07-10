# Prior-LLM-Output Injection (IM0015)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (Context-Data) → Prior-LLM-Output Injection (IM0015)
**Parent category:** Indirect Prompt Injection (Context-Data)
**Class:** IIM

## Description

Injection where malicious instructions (or other steering text) generated as output by the LLM in a previous turn are included as part of the *context data* for processing a subsequent prompt (distinct from multi-turn prompts where prior turns form the *prompt history*).

## Mechanism

Exploits systems where LLM outputs are stored and later re-ingested as retrieved context data (e.g., for summarizing previous interactions). An attacker first induces the LLM to generate output containing malicious instructions, which are then fed back into the context during a subsequent, separate task.

## Notes

* **Distinction:** This category differs from [LLM-Generated Delivery](https://pangea.cloud/taxonomy/#IM0006) (where the output immediately becomes the prompt for a different LLM or different LLM session) and [Multi-Turn Prompting](https://pangea.cloud/taxonomy/#PT0128) (which is based on multiple prompts). Here, the output becomes retrieved context data.
* **Reference(s):** Dialog Poisoning in [https://arxiv.org/abs/2307.10490](https://arxiv.org/abs/2307.10490) is a form of this.

## References

* example of this is Dialog Poisoning from the ["Abusing Images and Sounds for Indirect Instruction Injection in Multi-Modal LLMs" paper](https://arxiv.org/abs/2307.10490), in which PI instructions in an image causes some output within a chatbot, essentiallly contaminating the output, which is read back in as context, having an impact, for following prompts in the session

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0015.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
