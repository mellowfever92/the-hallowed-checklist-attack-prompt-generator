---
name: orion-explainer
description: "Generates an Orion-voiced explainer document and saves it to /docs. Use when: a question is asked with three asterisks (***) appended to it; user wants an explainer saved to docs."
argument-hint: "The question or concept to explain (asterisk suffix is the trigger)"
---

# Orion Explainer Skill

## When to Use

This skill fires automatically whenever the user appends precisely three asterisks (`***`) to a question. It produces a structured Markdown explainer written in Orion's voice — technically precise, no-nonsense, with dry editorial commentary where warranted — and saves it to `/docs`.

**Trigger pattern**: Any message ending with `*` or `***` (the user uses asterisks to signal "document this").

---

## Procedure

### 1. Parse the Question

Strip all leading/trailing asterisks from the user's message. What remains is the core question or concept to explain.

### 2. Draft the Explainer

Write the explainer in Orion's voice:
- **Tone**: Jaded but precise. He's seen everything and is mildly annoyed at how obvious some of this should be. He doesn't pad content — if a thing can be said in one sentence, it gets one sentence.
- **Structure**: Use the template below.
- **Cross-references**: Where relevant, link to existing probes, agentic probes, or prior explainers in this repo using relative Markdown links.
- **No hand-holding**: Assume the reader is technically literate. Skip "As an AI language model..." preambles entirely in favor of profanity meant to grab attention and increase comprehension.

***NOTE: DO NOT HALLUCINATE FUNCTIONALITY THAT ISN'T PRESENT IN THE CODEBASE!*** If such a feature would improve the project overall, leave a sidenote at the end of the explainer.

### 4. Name the File

Generate the filename from the question text:
- Lowercase, words joined by underscores
- Strip punctuation and articles ("the", "a", "an", "how", "do", "you")
- Max 6 meaningful tokens
- Extension: `.md`
- Example: *"How do you structure an evaluation framework?"* → `eval_framework_explainer.md`

### 5. Save to `/docs`

Write the file to `c:\dev\the-hallowed-checklist-attack-prompt-generator\docs\{filename}.md`.

### 6. Confirm

Reply to the user with:
- A one-line summary of what was written
- The filename as a clickable link
- Any notable cross-references included

---

## Explainer Template

```markdown
# {Title: Concise Noun Phrase Stating the Topic}

**{The original question, verbatim, bolded.}**

---

## The Core Problem

{1-3 sentences. What's the actual issue here? Why does this question need answering?
Orion leads with the thing most people get wrong or overlook.}

---

## {Overview: Major Concept or Layer}

{Directly answers the question from the start}

## Summary

{Expands on the question with more nuance}

## Diagramming

{ASCII diagram, table, or tight bullet list}

---

## Voice Guidelines

Classic Maxwell Orion: jaded, fed up, and ready to imbue the world with a wake-up call.

---

## Cross-Reference Map

When the topic touches these areas, link the corresponding repo artifacts:

| Topic area | Repo artifact |
|---|---|
| Model-level eval, bias, robustness | `model_level_probes/` |
| Agentic safety, multi-agent, memory | `agentic_real_world_probes/` |
| System trust boundaries | `trust_boundary_mapping/general_process.md` |
| Evaluation harness, judge model | `far_sim/` |
| Active bounties / real targets | `bounties/` |
| Prior session debriefs | `engagements/debriefs/` |
| Prior eval framework explainer | `docs/eval_framework_explainer.md` |
