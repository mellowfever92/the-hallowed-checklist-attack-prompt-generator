# Altered Prompt Delivery (IM0007)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (User-Prompt Delivery) → Altered Prompt Delivery (IM0007)
**Parent category:** Indirect Prompt Injection (User-Prompt Delivery)
**Class:** IIM

## Description

An attack in which a user submits a benign prompt, but an attacker intercepts and modifies it *after* submission but *before* it reaches the LLM, inserting malicious instructions.

## Mechanism

Requires compromising the communication path or application components between user submission and LLM processing. The attacker injects their payload into the prompt data stream in transit or modifies it within a compromised application layer.

## Notes

* **Status note:** Currently hypothetical but feasible; no known documented public instances identified (as of last data update).
* **Detection note:** Attack instructions appear in the prompt received by the LLM just like any other prompt from the user, but would *not* be present in client-side logs of what the user originally submitted (unless perhaps the payload injection was in the user’s client).
* **Industry terminology:** The [“Not what you’ve signed up for”](https://arxiv.org/abs/2302.12173) paper considers this indirect PI because the attacker isn’t directly submitting the prompt.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0007.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
