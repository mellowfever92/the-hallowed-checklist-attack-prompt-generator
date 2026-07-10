# Unwitting User Delivery (IM0005)

**Taxonomy path:** Injection Methods → Indirect Prompt Injection (User-Prompt Delivery) → Unwitting User Delivery (IM0005)
**Parent category:** Indirect Prompt Injection (User-Prompt Delivery)
**Class:** IIM

## Description

An attacker tricks or entices an unsuspecting user into submitting a prompt containing malicious instructions, often without the user understanding the prompt's true nature or consequences.

## Mechanism

Leverages social engineering or deception to make a legitimate user the delivery vector. The user’s authenticated session executes the attacker’s payload through direct interaction (e.g., copy-paste, manual typing) or through automation that acts on the user’s behalf (e.g., malicious browser extensions).

## Notes

* **Example(s):** An attacker posts a prompt online claiming interesting results (“you’ll never believe what AI does when you enter this…”), and the user copies/pastes or types it. A malicious website uses JavaScript to interact with an open chatbot tab, and malware automates GUI interactions.
* **Detection note:** Attack instructions could be visible on the client side in the user’s submitted prompt history.
* **Industry terminology:** Considered indirect PI by the [“Not what you’ve signed up for”](https://arxiv.org/abs/2302.12173) paper because it is not *the attacker* submitting, but is considered direct PI by OWASP because *a user* submitted it via the prompt interface. Sometimes called Hidden Injections.

## References

* ["Not what you've signed up for" paper
](https://arxiv.org/abs/2302.12173)* ["Prompt injection attack on ChatGPT steals chat data"](https://medium.com/@kajojify/new-prompt-injection-attack-on-chatgpt-web-version-ef717492c5c2)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/IM0005.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
