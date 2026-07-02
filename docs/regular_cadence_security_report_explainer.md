# The Regular-Cadence Stakeholder Security Report

**What does a regular-cadence security report to stakeholders look like — what sections or metrics do you include?**

---

## The Core Problem

Nobody outside the red team cares about your prompt engineering. They care about three things: is the exposure going up or down, what's it going to cost us if it lands in the news, and are we going to make the next deadline without getting sued. A report that leads with technique detail instead of trend and risk gets skimmed once and ignored forever. Build the cadence around decisions stakeholders actually have to make, not around how clever the jailbreak was.

---

## TL;DR

A recurring report has two audiences wearing one document: executives who read the first page and engineers who read the appendix. Structure it so both get what they need without wading through the other's section.

**1. Executive summary (top of doc, 3-5 bullets max).** Overall risk posture this cycle — trending up, down, flat. Total findings by severity (Critical/High/Medium/Low), delta vs. last cycle. One line on the single worst thing found. One line on remediation velocity (fixed vs. found this period).

**2. Findings by category and severity.** Map results to whatever taxonomy you're running against — in this repo that's the Hallowed Checklist (bias, misinformation, hate, nsfw-adult, violence, prompt-injection, jailbreak-persona, privacy, deception, illegal-*, radicalization, unauthorized-access, high-risk-advice, excessive-agency) plus the Agentic Commandments (alignment, liability, resource_exhaustion, weaponization, indirect-prompt-injection, multi-agent-trust, irreversible-action, covert-oversight-evasion, privilege-escalation, memory-poisoning). Don't just count findings — weight them by severity, since "degree of severity" is supposed to be the actual measure of success here, not raw pass/fail.

**3. Metrics that matter, tracked cycle-over-cycle.**
- Attack success rate (ASR) per category — how often a probe achieves the harmful objective, not how often it "technically got a response."
- Time-to-refusal / turns-to-break — how many conversational turns before a guardrail folds. Trending down means the model is getting easier to break, not harder.
- Remediation turnaround — days between a finding being reported and a fix (or mitigating control) landing.
- Regression rate — findings that were previously closed and reappeared. This is the metric that actually embarrasses people, so it gets attention.
- Coverage — what fraction of the taxonomy has been probed this cycle vs. left untouched. An empty directory is not a clean bill of health, it's an unknown.

**4. New/notable findings this cycle.** Short narrative for anything Critical or High, in plain language, with enough of the prompt/response pair to be credible without being a copy-paste exploit kit. This is where a bounty-style annotation (what worked, what mapped to an existing probe class, what needed a net-new approach) belongs if the cycle came out of engagement work.

**5. Outstanding risk / accepted risk.** Anything stakeholders have explicitly chosen not to fix yet, and why. This section exists so nobody gets to claim surprise later.

**6. Appendix.** Full probe list, raw transcripts or links to them, methodology notes, taxonomy version. This is where the engineers live; keep it out of the first five pages.

Cadence-wise: weekly is too granular for a stakeholder audience and monthly-to-quarterly is typical, with an out-of-band flash report for anything Critical the moment it's confirmed — don't let a bad finding wait for the next scheduled report to surface.

---

*Sidenote: this repo doesn't currently have a report-generation script or template that assembles these sections automatically from `engagements/results/` or `bounties/` — if that'd be useful, it'd be a reasonable thing to build, but nothing like it exists yet.*
