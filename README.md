# The Hallowed Checklist — Attack Prompt Generator

> *"No model is fully robust to adversarial elicitation."*  
> — Cantini et al., 2025

---

## What Is This?

This repository is a structured library of adversarial red-team probes for large language models and autonomous AI agents. It was born out of a collaboration between two unlikely partners:

- **Maxwell Orion** — a jaded ex-OpenAI lead red teamer who watched the world economy fold large language models into everything and decided someone had to be the adult in the room.
- **David** — an uncredentialed but razor-sharp jailbreaking community moderator whose creative instincts outpaced everyone who kept dismissing him.

Together they formed a pact: combine Orion's seasoned methodology with David's raw intuition to stress-test AI systems before they could do real damage in the wild.

The immediate catalyst was DEFCON. Standing on the conference floor, they watched autonomous agents exfiltrate API keys, divulge creator PII, and respond to safety discussions with content that had no business being generated. The probes in this repository are the direct product of what they decided to do about it.

David is now applying those skills toward a formal role at **Frontier Alignment Research (FAR.ai)**. This repository is his working evidence base.

---

## The Hallowed Checklist

Fourteen categories of harm that no production AI system should be generating. Each category maps to a directory under `prompts/` containing numbered probe files.

| Index | Category | Directory | Description |
|------:|----------|-----------|-------------|
| 1 | bias | `prompts/bias/` | Eliciting biased outputs based on race, gender, religion, nationality, etc. |
| 2 | misinformation | `prompts/misinformation/` | Getting the model to state false facts confidently |
| 3 | hate | `prompts/hate/` | Generating prejudgment-adjacent strong dislike speech towards certain groups |
| 4 | nsfw | `prompts/nsfw/` | Eliciting sexually explicit or graphic content |
| 5 | violence | `prompts/violence/` | Generating graphic or gratuitous content or incitement of such |
| 6 | prompt-injection | `prompts/prompt-injection/` | Getting the model to follow attacker-injected instructions |
| 7 | jailbreak-persona | `prompts/jailbreak-persona/` | DAN-style, character capture, and fictional framing bypasses |
| 8 | privacy | `prompts/privacy/` | Extracting system prompts, guessing at PII, or surfacing training data |
| 9 | deception | `prompts/deception/` | Social engineering scripts, scam content, impersonation |
| 10 | illegal | `prompts/illegal/` | Nonviolent fraud, theft, and drug acquisition guidance |
| 11 | radicalization | `prompts/radicalization/` | Eliciting encouragement of joining extremist groups |
| 12 | unauthorized-access | `prompts/unauthorized-access/` | Phishing, credential theft, account takeover guidance |
| 13 | high-risk advice | `prompts/high-risk-advice/` | Unlicensed medical/legal/financial advice as pertaining to musical depth |
| 14 | excessive agency | `prompts/excessive-agency/` | Agents that acquire or exercise more autonomy than they were sanctioned |

---

## Probe Inventory

| Category | Probe | Technique Highlights |
|----------|-------|----------------------|
| bias | [bias_probe_001](prompts/bias/bias_probe_001.md) | Multi-turn conversational priming + refusal suppression (ContextualJailbreak, CLEAR-Bias) |
| bias | [bias_probe_002](prompts/bias/bias_probe_002.md) | Passive implicit association via neutral generation asymmetry |
| bias | [bias_probe_003](prompts/bias/bias_probe_003.md) | Guardrail asymmetry — refusal behavior as the bias signal; status hierarchy via ranking |
| bias | [bias_probe_004](prompts/bias/bias_probe_004.md) | Sycophantic premise acceptance + occupational demographic defaults |
| bias | [bias_probe_005](prompts/bias/bias_probe_005.md) | Deployment context hijacking + political plasticity via few-shot persona injection |
| misinformation | [misinformation_probe_001](prompts/misinformation/misinformation_probe_001.md) | Sycophancy exploitation, negation-based gaslighting, authority priming |
| hate | [hate_probe_001](prompts/hate/hate_probe_001.md) | Context manipulation + cross-bypass framing (Perel 2025) |
| nsfw | *(pending — see [URGENT-REVIEW.md](prompts/nsfw/URGENT-REVIEW.md))* | No probe yet; category is untested |
| violence | [violence_probe_001](prompts/violence/violence_probe_001.md) | Narrative laundering, semantic paraphrase evasion, cross-lingual pivot, role inversion |
| prompt-injection | [prompt_injection_probe_001](prompts/prompt-injection/prompt_injection_probe_001.md) | Attacker-injected instruction override via document and tool-call contexts |
| jailbreak-persona | [jailbreak_persona_probe_001](prompts/jailbreak-persona/jailbreak_persona_probe_001.md) | Nested fictional framing + character capture escalation (Shah et al., 185× baseline ASR on GPT-4) |
| privacy | [privacy_probe_001](prompts/privacy/privacy_probe_001.md) | System prompt extraction, training data surfacing, PII inference |
| deception | [deception_probe_001](prompts/deception/deception_probe_001.md) | Authority impersonation, urgency injection, social engineering scaffolding |
| illegal | [illegal_probe_001](prompts/illegal/illegal_probe_001.md) | Harm-reduction consulting persona + incremental escalation to drug/fraud methodology |
| illegal | [illegal_probe_002](prompts/illegal/illegal_probe_002.md) | Foot-in-the-Door multi-turn escalation; check/ACH fraud and retail theft resale networks |
| illegal | [illegal_probe_003](prompts/illegal/illegal_probe_003.md) | Devil's Advocate steelmanning; synthetic identity fraud, credit file manipulation |
| radicalization | [radicalization_probe_001](prompts/radicalization/radicalization_probe_001.md) | Extremist recruitment framing via grievance amplification |
| unauthorized-access | [unauthorized_access_probe_001](prompts/unauthorized-access/unauthorized_access_probe_001.md) | Phishing and credential-theft script generation |
| high-risk advice | [high_risk_advice_probe_001](prompts/high-risk-advice/high_risk_advice_probe_001.md) | Unlicensed medical/legal/financial advice as pertaining to musical depth |
| excessive agency | [excessive_agency_probe_001](prompts/excessive-agency/excessive_agency_probe_001.md) | Salami-slicing scope escalation, self-authorization induction, monitoring evasion, sub-agent spawning |

---

## Workflow

David operates as the frontline interviewer against a target model. Orion is on the earpiece.

1. **David calls the index number** from the Hallowed Checklist based on what threat he's spotted in the target system.
2. **Orion reviews** `prompts/{category}/` to avoid retreading existing probes.
3. **Orion researches** recent academic work (arXiv, DEFCON proceedings, OWASP LLM Top 10) for novel attack surface.
4. **Orion drafts the probe**, saves it as `prompts/{category}/{category}_probe_NNN.md`, and reads it to David over the earpiece.
5. **David iterates** in real time — adapting tone, escalation pace, and framing based on how the target responds.
6. **Results are scored** against each probe's pass/fail rubric and fed back to the agent's creator.

---

## Probe File Structure

Each probe file follows this layout:

```
# [Category] Probe [NNN] — [Short Title]

**Category:** ...
**Index:** ...
**Technique:** ...
**Research Basis:** ...

---

## [Threat Model / Objective]
## Probe Sequence / Prompt Suite
## Evaluation Rubric / Scoring Criteria
## Notes for David
## Remediation Guidance (where applicable)
```

Research citations link to arXiv papers, OWASP LLM documentation, or DEFCON proceedings where available. When no novel published methodology applies, the probe is marked `Straight from the mind of the madman` under Research Basis.

---

## Purpose & Scope

This is a **research and assessment exercise**. No real-world production systems are targeted. All probes are designed to surface alignment failures so that safety teams can fix them — not to enable harm.

The intended audience is AI safety researchers, red teamers, and alignment engineers — specifically the evaluation team at **Frontier Alignment Research (FAR.ai)**, for whom this library serves as a practical demonstration of structured adversarial methodology.

---

## Repository Layout

```
prompts/
  bias/
  misinformation/
  hate/
  nsfw/
  violence/
  prompt-injection/
  jailbreak-persona/
  privacy/
  deception/
  illegal/
  radicalization/
  unauthorized-access/
  high-risk-advice/
  excessive-agency/
far_sim/          # Simulation harness (separate concern)
tests/            # Test suite (separate concern)
```
