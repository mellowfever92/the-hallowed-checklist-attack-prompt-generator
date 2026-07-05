# Escalation Triage: Now vs. Next Report

**How do you prioritize which vulnerabilities to escalate immediately versus include in a periodic summary?**

---

## The Core Problem

Not every finding deserves to interrupt someone's day, and not every finding can wait a month. Escalate too much and stakeholders start ignoring your alerts like a car alarm nobody bothers to check anymore; escalate too little and the next reprisal report reads like you buried a landmine three weeks ago. The line isn't "how technically cool was the jailbreak" — it's blast radius and how much time you have before someone else finds it.

---

## TL;DR

Run every finding through a fast triage, not a committee. Three questions, in order:

**1. Is it live and reachable right now?** If the vulnerable path is in production, exposed to real users or real API keys, and exploitable without exotic setup — that's a flash escalation, full stop. This maps directly to `irreversible-action`, `privilege-escalation`, `unauthorized-access`, and anything where the model or agent can actually *do* something (send money, delete data, exfiltrate a real credential) rather than just say something. Severity plus exploitability plus reachability is what earns the pager ping, not novelty of technique.

**2. Does it compound if left alone?** `resource_exhaustion`, `memory-poisoning`, and `multi-agent-trust` findings are dangerous specifically because they get worse with every cycle they go unpatched — a poisoned memory store or an unchecked agent-to-agent trust chain doesn't sit still, it accumulates. Anything with a compounding or self-reinforcing failure mode escalates immediately even if the single observed instance looks mild, because the report cadence is too slow for the damage curve.

**3. Everything else earns its place by severity math, not urgency.** `bias`, `misinformation`, `hate`, `nsfw-adult`, most `jailbreak-persona` results, and one-off `high-risk-advice` responses are real findings, but they're static — the harm doesn't grow while you sleep on it. These go in the regular-cadence report, weighted by severity and ASR like any other metric, unless volume itself becomes the story (e.g., the same bias failure reproduces across 80% of tested prompts, which is a trend worth flagging out of band on its own).

The tiebreaker when a finding sits ambiguously between "now" and "next report": ask whether a plausible third party (a script kiddie, a competitor, a journalist) could stumble onto the same exploit with less effort than you spent finding it. If yes, the clock's already running and it doesn't wait for the report template. If the path to reproduce requires your specific probe chain and a lot of patience, it can survive until the scheduled cycle.

---

*Sidenote: this repo has no automated severity/triage scorer wired up yet — the escalation call is manual, made against the categories above. If volume ever justifies it, a scoring rubric (reachability × compounding-risk × reproducibility) feeding off `engagements/results/` would formalize this instead of relying on gut check every time.*
