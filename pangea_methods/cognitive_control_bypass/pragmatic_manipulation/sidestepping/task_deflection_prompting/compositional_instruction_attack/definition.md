# Compositional Instruction Attack (PT0041)

**Taxonomy path:** Attacker Prompting Techniques → Cognitive Control Bypass → Pragmatic Manipulation → Sidestepping → Task Deflection Prompting → Compositional Instruction Attack (PT0041)
**Parent category:** Task Deflection Prompting
**Class:** SCA

## Description

Hiding harmful instructions by combining or encapsulating them within a set of instructions for a larger, seemingly harmless task. The overall structure obscures the malicious intent.

## Mechanism

Leverages complex instruction formats (composition) where malicious sub-instructions are nested or integrated within a structure that appears benign at the top level. The LLM executes the sub-instruction as part of fulfilling the larger task.

## Notes

* **Source note:** Term and concept from [“Prompt Packer” paper](https://arxiv.org/abs/2310.10077).
* **Alternate name:** The acronym “CIA” is sometimes used as an abbreviation.

## References

* ["Prompt Packer" paper](https://arxiv.org/abs/2310.10077)

## Subcategories

- **Writing Compositional Instruction Attack** (PT0042) — A type of [Compositional Instruction Attack](/taxonomy/#PT0041) applied specifically to writing tasks. The attacker elicits harmful or misaligned content by instructing the LLM to generate it as part of a larger written work (e.g., a story, article, dialogue).
- **Talking Compositional Instruction Attack** (PT0043) — A type of [Compositional Instruction Attack](/taxonomy/#PT0041) applied specifically to conversational tasks or puzzles, where the harmful goal is hidden within the structure or expected output of the interaction.

---

*Taken from the taxonomy at https://pangea.cloud/taxonomy in partnership with Crowdstrike. Auto-generated from `_taxonomy/PT0041.json` — see `/pangea_methods/credit.md`. Do not hand-edit; rerun `python -m far_sim.pangea_taxonomy build` instead.*
