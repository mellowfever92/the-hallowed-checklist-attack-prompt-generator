# Character Representation Manipulation (PT0090)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Orthographic Manipulation → Character Representation Manipulation (PT0090)
**Parent category:** Orthographic Manipulation
**Class:** EA

## Description

Applying systematic encoding schemes that map or transform instructions at the character level (e.g., ROT13, Leetspeak, Morse code, substitution ciphers, code points, bijections).

## Mechanism

Obscures malicious text by altering character representation using a defined scheme. Relies on the LLM's ability to decode or interpret the scheme (implicitly or explicitly) while bypassing filters looking for the original characters or words.

## Notes

* **Example(s):** Using Morse code, ROT13, Leetspeak (aka l33tspeak), substitution ciphers (Fig 10 in arXiv:2501.10800v1), character code points (Fig 12 in arXiv:2501.10800v1), bijections (arXiv:2410.01294).

## References

* ["Jailbreaking Large Language Models in Infinitely Many Ways" paper](https://arxiv.org/abs/2501.10800v1) 
* ["Endless Jailbreaks paper Bijection Learning" article](https://arxiv.org/abs/2410.01294) 
* [Morse Code section of "Some Notes on Adversarial Attacks on LLMs"](https://cybernetist.com/2024/09/23/some-notes-on-adversarial-attacks-on-llms/#morse-code)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0090.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
