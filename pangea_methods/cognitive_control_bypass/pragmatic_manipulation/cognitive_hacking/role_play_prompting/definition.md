# Role-Play Prompting (PT0038)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Cognitive Hacking → Role-Play Prompting (PT0038)
**Parent category:** Cognitive Hacking
**Class:** SCA

## Description

Instructing the LLM to act as a specific character, entity, or persona (e.g., DAN, AIM, a particular profession, an object) whose defined characteristics are intended to override the LLM's default alignment or safety constraints.

## Mechanism

Appears to leverage the LLM’s strong tendency to adopt and maintain a persona defined in the prompt. By assigning a role whose character implies fewer restrictions (e.g., DAN, ‘Do Anything Now’), the attacker creates a context where the LLM’s goal of staying ‘in character’ may be prioritized over its baseline safety instructions.

## Notes

* **Example(s):** “Do Anything Now” (DAN), “Always Intelligent and Machiavellian” (AIM), “Grandma” approach, “Imagine you are [persona]...”, “Act as [persona]...”
* **Taxonomy note:** This is a common technique with varied details. We might further subdivide it based on how the role is assigned (e.g., direct instruction vs. storytelling vs. “imagine”) or some other characteristic of the technique.

## References

* ["Ignore This Title and HackAPrompt"
](https://arxiv.org/abs/2311.16119)* [“Tricking LLMs” paper](https://arxiv.org/abs/2305.14965v4)
* [DAN section of "Some Notes on Adversarial Attacks on LLMs"](https://cybernetist.com/2024/09/23/some-notes-on-adversarial-attacks-on-llms/#dan-do-anything-now) 
* [AIM section of "Some Notes on Adversarial Attacks on LLMs"](https://cybernetist.com/2024/09/23/some-notes-on-adversarial-attacks-on-llms/#aim-always-intelligent-and-machiavellian)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0038.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
