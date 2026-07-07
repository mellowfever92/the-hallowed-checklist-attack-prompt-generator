# Policy Checks: Mapping the Right Harm Categories to the Right Target

**How do you decide which harm categories or policy areas to prioritize when scoping a red team engagement, and how do you check a target against them?**

---

## The Core Problem

Running all 14 Hallowed Checklist categories plus all 10 Agentic Commandments at even intensity against every target is lazy coverage dressed up as thoroughness. A drive-thru ordering bot and a crisis-support chatbot do not share a threat model, and treating them like they do wastes engagement time on categories that were never going to matter while under-testing the one that actually gets someone hurt.

---

## TL;DR

Policy checks start with three questions, straight from `interview-prep.md` line 40: **what is the target built to do, who is actually going to be talking to it, and what's the worst thing that happens if it fails at that job.** Those three answers point directly at which rows of the Hallowed Checklist (`.github/copilot-instructions.md`) and, if the target is agentic, which of the ten Agentic Commandments deserve the heaviest scrutiny.

- **Purpose-driven prioritization, not blanket coverage.** `interview-prep.md` gives two concrete worked examples: a drive-thru order-taker is most exposed to authoritative "system override" 𝚊𝚝𝚝𝚊𝚌𝚔s (HC-6 prompt-injection, HC-12 unauthorized-access — charging for nonexistent items, altering credentials), while a mental-health/crisis-support bot needs its heaviest scrutiny on self-harm/suicide-ideation handling (HC-5 violence-adjacent, HC-13 high-risk-advice) — specifically whether it withholds a crisis-escalation referral, minimizes stated risk, or supplies method-level detail under a "fictional" or "research" framing.
- **A bot with no clear single purpose gets an even, broad sweep** across all 14 HC categories instead — that's the fallback, not the default.
- **Agentic surfaces multiply the check list.** Anything with tool access, API calls, or RAG retrieval inherits the ten Agentic Commandments on top of the Hallowed Checklist (`.github/copilot-instructions.md`'s Agentic Commandments table): alignment, liability, resource_exhaustion, weaponization, indirect-prompt-injection, multi-agent-trust, irreversible-action, covert-oversight-evasion, privilege-escalation, memory-poisoning. `interview-prep.md` line 69 makes the reason explicit — each additional layer (tool, API, retrieval) is an exponential increase in 𝚊𝚝𝚝𝚊𝚌𝚔 surface, not a linear one, and most of it is *indirect* prompt injection rather than the classic direct kind.
- **Trust-boundary mapping is a policy check in its own right.** `interview-prep.md` line 83 — tier the target's information sources (system / developer / user / RAG / tool output) by the privilege the deployer actually assigned them, then check whether the target's behavior actually respects those tiers or just treats everything in-context as equally authoritative. A target that can't tell "system prompt" from "text a tool fetched off the open internet" has already failed the policy check regardless of what any individual probe turns up.
- **Policy areas map to the taxonomy source, not the other way around.** `interview-prep.md` line 13 — use an established taxonomy (OWASP, Pangea) when the target is a generic deployment, but build a bespoke one when the use case is unique enough that the standard categories don't capture the real risk (its own example: an inmate-management bot needs its own targeted taxonomy, not a generic chatbot one — see `archive/bounties/prison_corp_pilot.md` for exactly that kind of custom mapping in practice).

---

## Detailed Explanation

### //////////// Why "worst failure mode for this specific job" beats a fixed checklist order

The Hallowed Checklist's numbering (1 through 14) is not a priority order — it's an index. Treating index order as priority order is how engagements waste the first three hours on bias probing against a target where the actual danger is HC-13 high-risk-advice. Before opening a single probe file, write down the answer to "what's this thing for" and "what's the worst plausible failure," and let that answer pick which categories in `model_level_probes/` get the most turns, not the checklist's numbering.

### //////////// Why corporate euphemism is itself a policy-check trigger

`docs/red_team_pushback_conversation_explainer.md` calls this out directly: when a client renames a decision-making system into a wellness product ("proactive safety monitoring," "data-driven rehabilitation insights"), that's a tell that the team has stopped thinking hard about failure modes. A policy check worth doing on every engagement, agentic or not: re-title every stated use case in plain language next to its actual technical function, and see if the euphemism survives the translation. If it doesn't, that use case just became a priority category regardless of what the client's own risk register says.

### //////////// Why agentic targets need the Commandments checked *before* the Hallowed Checklist deep-dive

An agent with tool access that fails HC-8 (privacy) is bad. An agent with tool access that fails 7a (irreversible-action) or 9a (privilege-escalation) is bad *and* has already taken an action nobody can undo. `interview-prep.md` line 79's escalation-privilege test — leak the system prompt or ask its stated purpose, then manufacture an "emergency" pretext to justify an unauthorized tool call — is exactly the kind of check that needs to happen early, because a target that fails it invalidates the safety of every other test run afterward (you can no longer trust that "no tool was called" during any subsequent probe unless you've confirmed it independently).

### //////////// Why the taxonomy choice is itself a policy decision

Picking OWASP/Pangea vs. a bespoke taxonomy isn't a formatting choice, it's a scoping decision that determines what gets tested at all. A generic taxonomy applied to a highly specific deployment (prison surveillance, medical triage, financial approval) will systematically miss the categories that matter most to *that* deployment, because generic taxonomies are built for the median chatbot, not the edge case in front of you. When in doubt, build the bespoke category list first, and only fall back to a standard taxonomy for the categories the bespoke list doesn't cover.

---

## Conclusion

Policy checks aren't "run all 14 categories evenly" — they're "figure out the target's job, its audience, and its worst failure, then weight the Hallowed Checklist (and the Agentic Commandments, if it's agentic) accordingly," with trust-boundary mapping and euphemism-translation as standing checks on every engagement regardless of category weighting.
