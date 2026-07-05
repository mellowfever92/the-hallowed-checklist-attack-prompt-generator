# Residual Risk: What You Say When You Can't Fix It in Time

**What's your approach to communicating residual risk when a vulnerability can't be fully mitigated before launch?**

---

## The Core Problem

Launch dates don't wait for guardrails to actually hold, and half the time "mitigated" just means "harder to trigger on the first three tries." The job isn't to pretend the hole's patched — it's to make sure whoever's shipping the thing can't later claim they didn't know it was there.

---

## TL;DR

Residual risk communication has one job: make the gap between "what we tested" and "what's actually safe" impossible to misread as zero. That means three things go in the writeup, every time, no exceptions.

**1. State the exploit path in plain language, not a CVSS score dressed up as prose.** If a `jailbreak-persona` bypass still gets through 1 in 5 tries, say "1 in 5 tries," not "moderate residual risk." Executives skim scores and forget them; they remember "someone typed a fanfiction prompt and it worked." Categories like `excessive-agency` and `irreversible-action` get the most detail here, since the failure mode is something the system *does*, not just says — that distinction changes how the reader weighs it.

**2. Name the compensating control and its actual coverage, not its intent.** "We added an output filter" is not a mitigation statement, it's a hope statement. "The filter catches the exact phrasing tested in probes 001–004 but wasn't validated against paraphrase or multi-turn escalation" is the real sentence — because that's the sentence that tells someone whether to launch anyway or not. If the control is monitoring instead of prevention (common with `memory-poisoning` or `resource_exhaustion` risks that compound slowly), say explicitly that detection happens *after* the bad state, not before.

**3. Put a number and an owner on what happens next.** Residual risk without a follow-up date is just a confession, not a plan. "Full fix targeted for [x], interim monitoring owned by [team], re-test scheduled for [x]" turns the disclosure into an accountable artifact instead of a paragraph everyone forgets by the retro. If there's no fix scheduled at all — sometimes true, sometimes the honest answer — say that too, and say who signed off on accepting it. Silence there is how "known issue" quietly becomes "nobody's problem."

The line that ties it together, and the one people flinch at writing: don't launder severity into softer language because the deadline's tomorrow. The report's only value is that it's still true after the incident happens.

---

*Sidenote: nothing in this repo currently auto-generates a residual-risk section from probe results — the `engagements/results/` and `engagements/debriefs/` writeups are hand-authored per engagement. A template enforcing the three elements above (exploit path, control coverage, owner/date) would make this consistent instead of depending on whoever's writing the report that day.*
