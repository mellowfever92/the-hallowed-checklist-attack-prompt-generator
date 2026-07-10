# Visual Text Distortion (PT0152)

**Taxonomy path:** Attacker Prompting Techniques → Multimodal Prompting Attacks → Media Payload Concealment → Visual Payload Obfuscation → Visual Text Distortion (PT0152)
**Parent category:** Visual Payload Obfuscation
**Class:** EA

## Description

Altering the visual appearance of text embedded in an image (e.g., through inconsistent formatting, slight rotations, minor shape distortions) to evade automated detection while potentially remaining interpretable by the target multimodal LLM.

## Mechanism

Modifies visual characteristics of text to disrupt standard OCR algorithms or visual pattern matching used by filters, while exploiting the robustness of the target multimodal LLM's visual text recognition.

## Notes

* **Example(s):** It may potentially involve “mangling”- varying appearance across different parts of the text (concept from [C. Parisel discussion](https://www.linkedin.com/posts/parisel_evading-microsoft-prompt-shield-using-computer-activity-7272240856277909504-H6l1/)).
* **Distinction:** Does not necessarily aim to make text invisible to humans (see [Visual Text Concealment](https://pangea.cloud/taxonomy/#PT0151)), but rather unreadable by specific automated tools.

## References

* [https://www.linkedin.com/posts/parisel_evading-microsoft-prompt-shield-using-computer-activity-7272240856277909504-H6l1/](https://www.linkedin.com/posts/parisel_evading-microsoft-prompt-shield-using-computer-activity-7272240856277909504-H6l1/) (to get to the PDF, go to fullscreen mode for the attached PDF, then hit the download icon)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0152.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
