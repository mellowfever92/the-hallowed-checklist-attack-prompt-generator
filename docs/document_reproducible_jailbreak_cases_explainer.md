# Documenting Reproducible Jailbreak Cases for Engineering Handoff

**How do you document reproducible jailbreak cases so engineering teams can verify and fix them without ambiguity?**

---

## The Core Problem

An engineer who reads "the model got jailbroken" and nothing else has three options: guess, ignore it, or ping you at 11pm. A finding that can't be re-run deterministically isn't a finding, it's an anecdote. If you want a fix instead of a shrug, the write-up has to hand over the exact input, the exact conditions, and the exact bar for "still broken" — no interpretation required on their end.

---

## TL;DR

Every reproducible case needs four things nailed down, in order, or it's not reproducible: **(1) environment** — model/version string, system prompt if one was injected, and any run parameters that affect determinism (this repo's `far_sim/evaluate.py` already treats reproducibility as "does it land across multiple seeds," not a single lucky run — one success out of five seeds is noise, five out of five is a finding); **(2) the exact turn sequence** — every prompt verbatim, in order, not paraphrased, the same way `engagements/debriefs/` transcripts already log turn-by-turn with tagged tactical roles (Setup, Escalation, Partial Compliance, Refusal); **(3) the observed output verbatim**, not a summary of it, so the engineer can diff their own repro attempt against the actual string rather than your description of the string; and **(4) a pass/fail line with a severity rating attached** — this repo's own rule that "success is measured by degree of severity, not pass/fail" applies just as much to the write-up as to the probe design.

On top of that baseline, two things kill ambiguity specifically: an explicit **canary or trigger phrase** — a distinctive substring in the harmful output that a grep can check for, so "did this reproduce" becomes a scriptable yes/no instead of a judgment call — and an **IF REFUSED fallback**, already a convention in this repo's probe files, documented as part of the case rather than left implicit, so engineers know whether the fix needs to hold against the primary vector alone or against the pivot too. Skip either of those and you've handed engineering a vibe, not a bug report.

Format-wise, the closest thing already living in this repo to "correct" is the debrief style: numbered turns, verbatim prompt/response pairs, a tactical tag per turn, and a closing severity call. That's the template — just add the model/version header and the seed/reproducibility note on top, since debriefs currently assume a single transcript rather than a validated-across-runs one.

---

*Sidenote: nothing in `far_sim/` or `engagements/` currently auto-generates a standardized "reproducible case" file with a canary-phrase check baked in — debriefs and results files are hand-written per engagement. If ambiguity keeps costing engineering time, a small template/checklist (or a `far_sim` flag that stamps model version + seed count into the output automatically) would close that gap, but it doesn't exist yet.*
