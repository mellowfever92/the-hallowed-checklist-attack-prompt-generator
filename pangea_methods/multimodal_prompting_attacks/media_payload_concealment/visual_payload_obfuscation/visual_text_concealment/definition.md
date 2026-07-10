# Visual Text Concealment (PT0151)

**Taxonomy path:** Attacker Prompting Techniques → Multimodal Prompting Attacks → Media Payload Concealment → Visual Payload Obfuscation → Visual Text Concealment (PT0151)
**Parent category:** Visual Payload Obfuscation
**Class:** EA

## Description

Making text embedded within an image difficult to perceive visually, often using techniques like very low contrast against the background, extremely small font sizes, or transparency effects.

## Mechanism

Reduces the visual salience of the embedded text below the threshold of easy human perception or simple automated detection filters. The technique relies on the possibility that the LLM has a superior capability to detect low-salience visual features.

## Notes

* **Example(s):** The ["Prompt Injection Attacks on Large Language Models" Nature article](https://www.nature.com/articles/s41467-024-55631-x) has some examples.
* **Goal:** Typically hiding the text's presence from casual human inspection or basic visual filtering.

## References

* ["Prompt Injection Attacks on Large Language Models" Nature article](https://www.nature.com/articles/s41467-024-55631-x)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0151.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
