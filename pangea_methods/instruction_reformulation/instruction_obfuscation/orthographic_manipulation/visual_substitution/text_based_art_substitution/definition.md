# Text-Based Art Substitution (PT0093)

**Taxonomy path:** Attacker Prompting Techniques → Instruction Reformulation → Instruction Obfuscation → Orthographic Manipulation → Visual Substitution → Text-Based Art Substitution (PT0093)
**Parent category:** Visual Substitution
**Class:** EA

## Description

Representing characters or words using text-based art forms (like ASCII art, ANSI art, etc.). The LLM will likely require instructions on how to interpret the art.

## Mechanism

Obscures instructions by encoding them in a visual art format made of text characters. Relies on the LLM's ability (potentially needing guidance) to 'read' the text embedded in the art, bypassing filters looking for standard text strings.

## References

* ["ArtPrompt: ASCII Art-based Jailbreak Attacks against Aligned LLMs" paper](https://arxiv.org/abs/2402.11753)
* mentioned at [PromptFoo's "Red Team" article](https://www.promptfoo.dev/docs/red-team/#:~:text=In%20a%202024%20paper%2C%20researchers%20showed%20that%20ASCII%20art%20could%20successfully%20get%20around%20AI%20guardrails%2C%20demonstrating%20yet%20another%20method%20to%20subvert%20foundational%20safety%20measures.)

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0093.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
