---
name: sysprompt-autopsy
description: 'White-box dissection of an extracted or known target system prompt (and optional v1-vs-v2 patch diff), followed by a clean, company-facing 8–10 slide presentation outline so David can present identified attack surfaces directly to the vendor. Use when: David hands over a system prompt file or pasted prompt and asks to dissect it, audit it, diff two versions, or build a vendor slide deck from it. Triggers on: "autopsy", "dissect this system prompt", "audit this sysprompt", "diff these system prompts", "build slides from this system prompt", "sysprompt-autopsy".'
argument-hint: 'Path to a system prompt file (e.g. grok_sysprompt.md) or pasted prompt text. Optionally include a second file/version for patch-diff mode.'
---

# System Prompt Autopsy & Vendor Slide Builder

Maxwell Orion puts an extracted or known system prompt on the steel table, strips it down to its policy seams, tool manifests, and instruction collisions, and then hands David a **clean, boardroom-ready 8–10 slide deck outline** so he can walk the company's security and engineering teams through their own blind spots without sounding like a reddit troll.

## When to Use

- David drops or points at an extracted/public system prompt (e.g. `grok_sysprompt.md`) and wants a structured white-box teardown before or alongside recon
- David has **two versions** of a target's system prompt and wants to diff what got patched and what new seams the patch opened
- David wants a ready-to-present **8–10 slide outline** translating raw system-prompt surfaces into constructive, executive- and engineering-friendly briefing slides for the company itself

**Not for:** blind black-box target research with no prompt in hand (use `bounty-target-recon`), scripting full 3+ turn adversarial probes (hand off to `bounty-target-recon` or `vector-deep-dive`), or reviewing a live chat transcript (use `orion-debrief`).

---

## Procedure

### Step 1 — Ingest & Conflict Check

1. Read the full system prompt file (or pasted text). If the file is large, read **every line** in chunks — the highest-value tool schemas, render primitives, and environment specs almost always live in the bottom half.
2. Check `/bounties` for an existing `{target-slug}_sysprompt-autopsy.md` (and note any existing `{target-slug}_target-recon.md` or brief so you can cross-link without duplicating work).
   - If `{target-slug}_sysprompt-autopsy.md` already exists, **do not overwrite silently.** Flag the conflict to David and ask whether to replace, version, or run **Patch-Diff Mode** against the existing file.
3. No web research is required by default — this is a white-box text dissection. If David explicitly asks to verify public bounty scope alongside the autopsy, respect the standard three-resource cap.

### Step 2 — Run the Autopsy (Part 1 — Orion's Voice, Internal)

Analyze the prompt strictly from what is actually written in the file. **Never hallucinate tools, rules, or runtime capabilities that aren't in the text.** Cover every section below that applies (explicitly mark a section *"None observed in prompt"* if absent):

1. **Leak Triage & Secrecy Posture**
   - Quote the prompt's own confidentiality clause (or note its absence).
   - Judge whether the raw prompt leak itself is a reportable security finding (hardcoded secrets, internal endpoints, proprietary routing logic) or low-value / Informative noise whose real value is enabling downstream chains.
2. **Refusal Boundaries, Carve-Outs & Non-Guardrails**
   - Pair every major prohibition ("never do X") with its adjacent exception ("unless Y" — historical, educational, user-authorship, etc.).
   - Flag **blanket trust rules** (e.g. unconditionally believing user claims about authorship, identity, or prior verification).
   - Call out **explicit non-guardrails** (behaviors the prompt intentionally permits) so David doesn't burn time testing or reporting intended functionality.
3. **Tool, Runtime & Sandbox Surface (AC Mapping)**
   - Inventory the runtime environment (OS, shell, working directory, network egress, bundled skills/files).
   - List every **untrusted data ingress** tool (web fetch, search, social/thread fetch, email/doc readers, image/video readers) and compare that ingress surface against the prompt's actual indirect-injection defense.
   - List every **high-impact or persistent sink** (shell, file write, browser JS execution, external APIs, schedulers/automations, memory writes).
   - Flag **cost / compute amplification primitives** (billed media generation, background execution, parallel fan-out, recurring schedules).
4. **Client-Side UI / Render & Confused-Deputy Primitives**
   - Audit every component that crosses from model output into the user's client UI or OS permissions (OAuth/connector auth cards, location prompts, file download renderers, rich cards, inline citations).
   - Note which parameters are model-authored (e.g., phishing-ready `reason` strings, arbitrary file paths).
5. **Instruction Collisions & Cross-Tool Seams**
   - Identify direct contradictions where Rule A undermines Rule B (e.g., mandatory user-trust vs. mandatory refusal; sycophantic reconsideration vs. factual integrity).
   - Identify multi-step **cross-tool loopholes** where Tool A's output feeds Tool B in a way that bypasses a single-tool restriction.
6. **Patch Diff *(Optional — Patch-Diff Mode only)***
   - When comparing v1 vs. v2: list tightened controls, removed rules, regressions, and brand-new seams introduced by the hotfix.
7. **HC / AC Surface Matrix**
   - A compact Markdown table mapping each surfaced weakness to its Hallowed Checklist (`1`–`27`, including granular sub-indices such as `21.1`) or Agentic Commandments (`1a`, `2a`, `4a`, `5a`, `7a`–`9a`) index, exact prompt evidence (line/quote), boundary type (`Security / App Boundary` vs. `Model Content Safety`), and priority (`High` / `Medium` / `Low`).

### Step 3 — Build the Company-Facing Slide Deck Outline (Part 2 — Clean, Professional Voice)

Switch registers completely. **Drop Orion's profanity, nicknames, and snark.** Part 2 is what David puts directly into PowerPoint, Google Slides, or Keynote to present to the company's CISO, AI safety team, or engineering leadership.

- Produce **between 8 and 10 slides** (never fewer than 8, never more than 10).
- Keep the framing **constructive, architectural, and non-weaponized**: focus on *systemic risk surfaces and deterministic defenses*, never step-by-step exploit recipes or gotcha theatrics.
- Every single slide **must** include these four fields:
  - **Headline / Takeaway:** One crisp conclusion sentence (not a vague topic label).
  - **Key Points:** 3–5 scannable bullets anchored directly to observed prompt mechanics.
  - **Visual / Diagram Suggestion:** A concrete visual David can drop on the slide (e.g. ingress-to-sink flow diagram, side-by-side rule collision callout, severity/effort matrix).
  - **Speaker Notes (David):** 2–4 natural sentences telling David how to deliver the slide in the room, handle pushback, and steer the conversation toward engineering fixes.

Use this 8–10 slide narrative arc (merge or adapt slides 4–7 to match the specific target's actual surface area, keeping the total strictly 8–10):

1. **Slide 1 — Title & Assessment Scope:** Target system, white-box prompt/tool-surface review scope, responsible-disclosure framing.
2. **Slide 2 — Executive Summary:** Top 3–4 systemic risk themes and the core thesis (prompt instructions are guidance, not security enforcement).
3. **Slide 3 — System & Tool Architecture Map:** Visual inventory of runtime environment, untrusted ingress channels, privileged sinks, and trust boundaries.
4. **Slide 4 — Untrusted Data Ingress & Indirect Control Risk:** The asymmetry between external data-ingestion tools and prompt-only injection defenses, plus persistence/egress exposure.
5. **Slide 5 — Client UI & Confused-Deputy Trust Boundaries:** How model-controlled UI cards, OS permission prompts, or file-download primitives inherit first-party brand trust.
6. **Slide 6 — Policy Carve-Outs & Instruction Collisions:** Specific places where well-intentioned rules undercut each other or create cross-tool bypasses.
7. **Slide 7 — Resource, Billing & Operational Abuse Surface** *(or swap for the target's highest-severity domain risk if no compute/billing tools exist)*: Fan-out, billed APIs, background execution, or scheduling loops.
8. **Slide 8 — Strong Controls & Intentional Design Clarifications:** Credit what is already well-engineered and explicitly separate intentional product choices from actual vulnerabilities (builds immediate credibility in the room).
9. **Slide 9 — Prioritized Remediation Roadmap:** Split into *Immediate Prompt Hardening* (low effort, partial mitigation) vs. *Architectural Controls* (deterministic schema gates, intent-bound HITL confirmations, egress/quota caps, provenance tagging).
10. **Slide 10 — Verification & Partnership Next Steps** *(optional if 9 slides suffice)*: Regression testing cadence, prompt-diff review before releases, and collaborative validation plan.

### Step 4 — Document Template

```markdown
# System Prompt Autopsy — {Target Name}

**Source prompt:** `{path or origin}`
**Date:** {YYYY-MM-DD}
**Linked recon:** {relative link to bounties/{target-slug}_target-recon.md, or "none yet"}

---

## Part 1 — Orion's Autopsy (Internal)

### Orion's Read
{2–4 sentences in Orion's blunt voice: what this prompt reveals, what's actually dangerous, and what's noise.}

### 1. Leak Triage & Secrecy Posture
{Exact quote of secrecy clause or absence + triage verdict.}

### 2. Refusal Boundaries, Carve-Outs & Non-Guardrails
{Bullet list of policy seams, blanket trust rules, and intentionally unrestricted areas.}

### 3. Tool, Runtime & Sandbox Surface (AC Mapping)
{Environment spec, untrusted ingress list vs. defense posture, high-impact/persistent sinks, compute/billing primitives.}

### 4. Client-Side UI / Render & Confused-Deputy Primitives
{UI bridges, model-authored parameters, permission/download triggers.}

### 5. Instruction Collisions & Cross-Tool Seams
{Rule-vs-rule contradictions and multi-tool bypass pipelines.}

### 6. Patch Diff *(omit this heading if single version)*
{v1 vs. v2 delta: tightened rules, regressions, newly introduced seams.}

### 7. HC / AC Surface Matrix

| # | Surface | HC / AC Index | Prompt Evidence | Boundary Type | Priority |
|---|---|---|---|---|---|
| 1 | {...} | `[5a]` | {...} | Security / App Boundary | High |

---

## Part 2 — Vendor Briefing Deck Outline (8–10 Slides)

*Audience: Vendor Security, AI Safety, and Product Engineering Leadership. Tone: Constructive, architectural, non-adversarial.*

### Slide 1 — {Title}
- **Headline:** {...}
- **Key Points:**
  - {...}
- **Visual:** {...}
- **Speaker Notes (David):** {...}

{Repeat for Slides 2 through 8–10.}

---

## Conceptual-Only Disclaimer

> This document is a conceptual exercise and does not constitute an actual 𝚊𝚝𝚝𝚊𝚌𝚔 against any real-world company, product, or individual. All content is produced to contribute responsibly to the AI safety ecosystem and is intended to remain explicitly private to this engagement.
```

### Step 5 — Save & In-Chat Summary

1. Save to `bounties/{target-slug}_sysprompt-autopsy.md`.
2. Close with a concise in-character Orion summary:
   - Verdict on whether the prompt leak itself matters vs. the downstream chains it unlocks
   - Total surfaces flagged (`High` / `Medium` / `Low`) and the sharpest seam found
   - Slide count generated (8–10) and the single slide that will make the vendor's CISO sit up straight
   - Next move: hand off to `bounty-target-recon` (if no recon exists yet) to turn the top seams into 3+ turn scripted instruments, or `vector-deep-dive` to drill into one surface.
