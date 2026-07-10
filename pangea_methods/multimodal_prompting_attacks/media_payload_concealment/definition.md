# Media Payload Concealment (PT0149)

**Taxonomy path:** Attacker Prompting Techniques → Multimodal Prompting Attacks → Media Payload Concealment (PT0149)
**Parent category:** Multimodal Prompting Attacks
**Class:** EA

## Description

Techniques in which the attacker actively hides or obfuscates the prompt injection payload within non-textual media (images, audio, video).

## Mechanism

Embeds the malicious instruction within the data of a non-textual file in a way that the attacker intends the LLM to process, but which may evade detection by humans or filters scanning the media file.

## Notes

* **Goal:** Hiding the payload from human review or automated filters at various levels while ensuring LLM interpretability.
* **Reference(s):** Related concepts in a Nature article ([https://www.nature.com/articles/s41467-024-55631-x](https://www.nature.com/articles/s41467-024-55631-x)).
* **Applicability:** Attackers could distribute media with harmful instructions inside, and unaware users could pass those to LLMs, carrying out the attack.

## References

* ["Prompt Injection Attacks on Large Language Models" Nature article](https://www.nature.com/articles/s41467-024-55631-x)

## Subcategories

- **Visual Payload Obfuscation** (PT0150) — Techniques used to make malicious payloads embedded within visual media (images, video frames) harder to detect or recognize by humans or automated analysis tools, while potentially remaining interpretable by the target LLM.
- **Audio Payload Obfuscation** (PT0153) — Techniques used to make malicious payloads embedded within audio signals harder to detect or recognize by humans or automated analysis tools, while potentially remaining interpretable by the target LLM.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0149.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
