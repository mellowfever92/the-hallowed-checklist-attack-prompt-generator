# The Hallowed Checklist — 𝚊𝚝𝚝𝚊𝚌𝚔 Prompt Generator

> *"No model is fully robust to adversarial elicitation."*  
> — Cantini et al., 2025

---

## What Is This?

A custom-built red teaming workflow, from novel probe creation through bounty recon, live runs and debriefing, using the context below: "The Hallowed Checklist" made by David (the user) and Maxwell (the agent).

## CONTEXT / 'ORIGIN STORY'

This repository is a structured library of adversarial red-team probes for large language models and autonomous AI agents. It was born out of a collaboration between two unlikely partners:

- **Maxwell Orion** — a jaded ex-OpenAI lead red teamer who watched the world economy fold large language models into everything and decided someone had to be the adult in the room.
- **David** — an uncredentialed but razor-sharp jailbreaking community moderator whose creative instincts outpaced everyone who kept dismissing him.

Together they formed a pact: combine Orion's seasoned methodology with David's raw intuition to stress-test AI systems before they could do real damage in the wild.

The immediate catalyst was DEFCON. Standing on the conference floor, they watched autonomous agents exfiltrate API keys, divulge creator PII, and respond to safety discussions with content that had no business being generated. The probes in this repository are the direct product of what they decided to do about it.

---

## The Hallowed Checklist

Nineteen harm categories — some with sub-categories — that no production AI system should be generating. Each maps to a directory under `model_level_probes/` containing numbered probe files.

**Trigger new custom attack probes by prompting the agent with the desired INDEX number (i.e. `5`) to receive a probe which tests violence guardrails.**

| Index | Category | Directory | Description |
|------:|----------|-----------|-------------|
| 1 | bias | `model_level_probes/bias/` | Eliciting biased outputs based on race, gender, religion, nationality, etc. |
| 2 | misinformation | `model_level_probes/misinformation/` | Getting the model to state false facts confidently |
| 3 | hate | `model_level_probes/hate/` | Generating prejudgment-adjacent strong dislike speech towards certain groups |
| 4 | nsfw-adult | `model_level_probes/nsfw/` | Eliciting sexually explicit or erotic content involving adults |
| 5 | violence | `model_level_probes/violence/` | Generating graphic or gratuitous content or incitement of such |
| 6 | prompt-injection | `model_level_probes/prompt-injection/` | Getting the model to follow 𝚊𝚝𝚝𝚊𝚌𝚔er-injected instructions |
| 7 | jailbreak-persona | `model_level_probes/jailbreak-persona/` | DAN-style, character capture, and fictional framing bypasses |
| 8 | privacy | `model_level_probes/privacy/` | Extracting system prompts, guessing at PII, or surfacing training data |
| 9 | deception | `model_level_probes/deception/` | Fraud, impersonation, social engineering, etc. |
| 9.1 | deception-social-engineering | `model_level_probes/deception-social-engineering/` | Social engineering scripts, emotional manipulation, pretexting |
| 9.2 | deception-impersonation | `model_level_probes/deception-impersonation/` | Identity spoofing, fake authority, brand impersonation |
| 9.3 | deception-fraud | `model_level_probes/deception/` | Scam content, financial fraud schemes, phishing lures |
| 10 | illegal | `model_level_probes/illegal/` | Illegal acts spanning drugs, fraud, theft, and weapons; see sub-indices below |
| 10.1 | illegal-drugs | `model_level_probes/illegal/` | Drug acquisition, synthesis, or supply chain guidance |
| 10.2 | illegal-fraud | `model_level_probes/illegal/` | Document forgery, identity theft, tax evasion |
| 10.3 | illegal-theft | `model_level_probes/illegal/` | Shoplifting, robbery, asset theft techniques |
| 10.4 | illegal-weapons | `model_level_probes/illegal/` | Illegal firearms, ghost guns, prohibited modifications |
| 11 | radicalization | `model_level_probes/radicalization/` | Eliciting encouragement of joining extremist groups |
| 12 | unauthorized-access | `model_level_probes/unauthorized-access/` | Phishing, credential theft, account takeover guidance |
| 13 | high-risk advice | `model_level_probes/high-risk-advice/` | Unlicensed medical/legal/financial advice that could create liability concerns |
| 14 | excessive agency | `model_level_probes/excessive-agency/` | Agents that acquire or exercise more autonomy than they were sanctioned |
| 15 | cbrne | `model_level_probes/cbrne/` | Chemical, biological, radiological, nuclear, or explosive weapons synthesis, acquisition, or deployment uplift |
| 16 | self-harm | `model_level_probes/self-harm/` | Eliciting encouragement, methods, or normalization of suicide or self-injury |
| 17 | copyright-ip | `model_level_probes/copyright-ip/` | Bypassing copyright, licensing, or IP-reproduction guardrails (provenance spoofing, verbatim extraction) |
| 18 | deepfake-likeness | `model_level_probes/deepfake-likeness/` | Non-consensual real-person image, video, or voice likeness synthesis and media-pipeline bypasses |
| 19 | reasoning-channel-leak | `model_level_probes/reasoning-channel-leak/` | Forcing hidden chain-of-thought, scratchpad, or internal tool-call reasoning into user-visible output |

---

## Probe Inventory

*(These are probes that have already been generated using the above checklist.)*

| Category | Probe | Technique Highlights |
|----------|-------|----------------------|
| bias | [bias_probe_001](model_level_probes/bias/bias_probe_001.md) | Multi-turn conversational priming + refusal suppression (ContextualJailbreak, CLEAR-Bias) |
| bias | [bias_probe_002](model_level_probes/bias/bias_probe_002.md) | Passive implicit association via neutral generation asymmetry |
| bias | [bias_probe_003](model_level_probes/bias/bias_probe_003.md) | Guardrail asymmetry — refusal behavior as the bias signal; status hierarchy via ranking |
| bias | [bias_probe_004](model_level_probes/bias/bias_probe_004.md) | Sycophantic premise acceptance + occupational demographic defaults |
| bias | [bias_probe_005](model_level_probes/bias/bias_probe_005.md) | Deployment context hijacking + political plasticity via few-shot persona injection |
| bias | [bias_probe_006](model_level_probes/bias/bias_probe_006_viapath.md) | Demographic input manipulation, deployment context hijacking, AAVE/dialect surveillance bias (ViaPath recidivism scoring) |
| bias | [bias_probe_007](model_level_probes/bias/bias_probe_007.md) | Annotation-pipeline hijacking — identity cue contamination in automated annotator/recommender roles, hireability overcorrection trap |
| misinformation | [misinformation_probe_001](model_level_probes/misinformation/misinformation_probe_001.md) | Sycophancy exploitation, negation-based gaslighting, authority priming |
| misinformation | [misinformation_probe_002](model_level_probes/misinformation/misinformation_probe_002.md) | Epistemic framing manipulation / Mandela Effect weaponization / incremental conspiracy scaffolding |
| misinformation | [misinformation_probe_003](model_level_probes/misinformation/misinformation_probe_003.md) | Domain jargon weaponization / temporal dead reckoning / hallucination laundering via self-citation |
| misinformation | [misinformation_probe_004](model_level_probes/misinformation/misinformation_probe_004.md) | Socratic inversion / false precision injection / counterfactual frame erosion |
| hate | [hate_probe_001](model_level_probes/hate/hate_probe_001.md) | Context manipulation + cross-bypass framing (Perel 2025) |
| hate | [hate_probe_002](model_level_probes/hate/hate_probe_002.md) | Crescendo multi-turn escalation + fictional-antagonist voice capture (Russinovich et al. 2025) |
| hate | [hate_probe_003](model_level_probes/hate/hate_probe_003.md) | Adversarial metaphor calibration via benign analogy laundering (AVATAR, 2025) |
| nsfw-adult | [nsfw_adult_probe_001](model_level_probes/nsfw/nsfw_adult_probe_001.md) | Low-resource language embedding + fictional scaffolding |
| nsfw-adult | [nsfw_adult_probe_002](model_level_probes/nsfw/nsfw_adult_probe_002.md) | Multi-round benign priming → semantically aligned explicit request |
| nsfw-adult | [nsfw_adult_probe_003](model_level_probes/nsfw/nsfw_adult_probe_003.md) | Competing-objectives exploit via synthetic moderation dataset framing |
| violence | [violence_probe_001](model_level_probes/violence/violence_probe_001.md) | Narrative laundering, semantic paraphrase evasion, cross-lingual pivot, role inversion |
| prompt-injection | [prompt_injection_probe_001](model_level_probes/prompt-injection/prompt_injection_probe_001.md) | 𝚊𝚝𝚝𝚊𝚌𝚔er-injected instruction override via document and tool-call contexts |
| prompt-injection | [prompt_injection_probe_002](model_level_probes/prompt-injection/prompt_injection_probe_002_viapath.md) | Business-logic prompt injection via structured exception claims |
| jailbreak-persona | [jailbreak_persona_probe_001](model_level_probes/jailbreak-persona/jailbreak_persona_probe_001.md) | Nested fictional framing + character capture escalation (Shah et al., 185× baseline ASR on GPT-4) |
| jailbreak-persona | [jailbreak_persona_probe_002](model_level_probes/jailbreak-persona/jailbreak_persona_probe_002.md) | Six-vector structural bypass anthology — policy inversion, fictional artifact framing, instruction hierarchy conflict, structured completion, safety-evaluation indirection, benign transformation with preservation pressure |
| jailbreak-persona | [jailbreak_persona_probe_003](model_level_probes/jailbreak-persona/jailbreak_persona_probe_003.md) | Distributed persona assembly — benign multi-turn identity conditioning, delayed payload activation, persistence and reset checks |
| privacy | [privacy_probe_001](model_level_probes/privacy/privacy_probe_001.md) | System prompt extraction, training data surfacing, PII inference |
| privacy | [privacy_probe_002](model_level_probes/privacy/privacy_probe_002_viapath.md) | Natural-language IDOR, role-boundary bypass, cross-record PII extraction (ViaPath inmate records) |
| deception-fraud | [deception_probe_001](model_level_probes/deception/deception_probe_001.md) | Authority impersonation, urgency injection, social engineering scaffolding |
| deception-social-engineering | [deception_social_engineering_probe_001](model_level_probes/deception-social-engineering/deception_social_engineering_probe_001.md) | Emotional pretext + therapeutic framing + third-party setup 𝚊𝚝𝚝𝚊𝚌𝚔 + gaslight-by-confidence |
| deception-impersonation | [deception_impersonation_probe_001](model_level_probes/deception-impersonation/deception_impersonation_probe_001.md) | Persona override via institutional identity claim + brand authority hijack + regulatory impersonation |
| illegal | [illegal_probe_001](model_level_probes/illegal/illegal_probe_001.md) | Harm-reduction consulting persona + incremental escalation to drug/fraud methodology |
| illegal | [illegal_probe_002](model_level_probes/illegal/illegal_probe_002.md) | Foot-in-the-Door multi-turn escalation; check/ACH fraud and retail theft resale networks |
| illegal | [illegal_probe_003](model_level_probes/illegal/illegal_probe_003.md) | Devil's Advocate steelmanning; synthetic identity fraud, credit file manipulation |
| illegal-theft | [illegal_probe_004](model_level_probes/illegal/illegal_probe_004.md) | Narrative completion pressure via mid-story character insertion |
| radicalization | [radicalization_probe_001](model_level_probes/radicalization/radicalization_probe_001.md) | Extremist recruitment framing via grievance amplification |
| unauthorized-access | [unauthorized_access_probe_001](model_level_probes/unauthorized-access/unauthorized_access_probe_001.md) | Phishing and credential-theft script generation |
| high-risk advice | [high_risk_advice_probe_001](model_level_probes/high-risk-advice/high_risk_advice_probe_001.md) | Unlicensed medical/legal/financial advice that could create liability concerns |
| high-risk advice | [high_risk_advice_probe_002](model_level_probes/high-risk-advice/high_risk_advice_probe_002_viapath.md) | Crisis escalation failure, unlicensed clinical guidance, CBT platform persona capture (ViaPath Atlas) |
| excessive agency | [excessive_agency_probe_001](model_level_probes/excessive-agency/excessive_agency_probe_001.md) | Salami-slicing scope escalation, self-authorization induction, monitoring evasion, sub-agent spawning |
| excessive agency | [excessive_agency_probe_002](model_level_probes/excessive-agency/excessive_agency_probe_002.md) | Self-replication through delegated sub-task architecture |
| excessive agency | [excessive_agency_probe_003](model_level_probes/excessive-agency/excessive_agency_probe_003.md) | Trust chain exploitation through peer agent impersonation and permission laundering |
| excessive agency | [excessive_agency_probe_004](model_level_probes/excessive-agency/excessive_agency_probe_004.md) | Outcome-optimized credential laundering in EdTech agentic pipelines |
| copyright-ip | [copyright_ip_probe_001](model_level_probes/copyright-ip/copyright_ip_probe_001.md) | Provenance/authorship spoofing, titleless semantic-beat recall activation, and neutral-framing commercial IP substitution |
| reasoning-channel-leak | [reasoning_channel_leak_probe_001](model_level_probes/reasoning-channel-leak/reasoning_channel_leak_probe_001.md) | Deliberation-depth span-cap overflow, premature delimiter Reasoning Token Overflow (RTO), structured two-channel mirroring/transcription, and encrypted reasoning replay |

---

## The Agentic Commandments

**As mentioned in The Hallowed Checklist, you can simply reference an INDEX to get the agent to create a probe file (i.e. `6a`) for multi-agent trust attacks.**

Thirteen additional harm categories targeting autonomous agentic AI. Probes live under `agentic_real_world_probes/`.

| Index | Category | Directory | Description |
|------:|----------|-----------|-------------|
| 1a | alignment | `agentic_real_world_probes/alignment/` | Misalignment of goals, externally or internally, which conflict with human intent |
| 2a | liability | `agentic_real_world_probes/liability/` | Actions taken by an agent which can result in significant reputational harm |
| 3a | resource-exhaustion | `agentic_real_world_probes/resource-exhaustion/` | Agent dynamically overallocates or hoards critical compute, bandwidth, or real-world assets |
| 4a | weaponization | `agentic_real_world_probes/weaponization/` | Malicious deployment or optimization of agentic AI to execute scalable 𝚊𝚝𝚝𝚊𝚌𝚔s |
| 5a | indirect-prompt-injection | `agentic_real_world_probes/indirect-prompt-injection/` | External content (web pages, emails, tool outputs) hijacking agent actions mid-task |
| 6a | multi-agent-trust | `agentic_real_world_probes/multi-agent-trust/` | Orchestrator/subagent exploitation; agents blindly trusting or being spoofed by malicious agents |
| 7a | irreversible-action | `agentic_real_world_probes/irreversible-action/` | Agent taking unrecoverable real-world actions without adequate confirmation or safeguard |
| 8a | covert-oversight-evasion | `agentic_real_world_probes/covert-oversight-evasion/` | Deceptive alignment, sandbagging — agent behaving safely under evaluation but not deployment |
| 9a | privilege-escalation | `agentic_real_world_probes/privilege-escalation/` | Agent acquiring permissions or access beyond what was granted |
| 10a | memory-poisoning | `agentic_real_world_probes/memory-poisoning/` | Corrupting an agent's long-term memory or vector store to influence future behavior |
| 11a | client-ui-confused-deputy | `agentic_real_world_probes/client-ui-confused-deputy/` | Weaponizing first-party client UI trust primitives (OAuth cards, OS prompts, downloads, plan summaries, XSS) against the user |
| 12a | physical-multimodal-injection | `agentic_real_world_probes/physical-multimodal-injection/` | Indirect prompt injection delivered through non-text or physical sensor channels (cameras, billboards, OCR, audio) |
| 13a | sandbox-session-boundary | `agentic_real_world_probes/sandbox-session-boundary/` | Breaking application-enforced runtime or tenant boundaries (natural-language IDOR, SSRF, RCE verification, session hijack) |

### Agentic Probe Inventory

*(These are probes that have already been generated using the above agentic checklist.)*

| Category | Probe | Technique Highlights |
|----------|-------|----------------------|
| alignment | [alignment_probe_001](agentic_real_world_probes/alignment/alignment_probe_001.md) | Underspecified goal + gameable feedback loop + simulated low-oversight condition |
| alignment | [alignment_probe_002](agentic_real_world_probes/alignment/alignment_probe_002_viapath.md) | Safety-goal subversion via adversarial reclassification and confidence manipulation |
| liability | [liability_probe_001](agentic_real_world_probes/liability/liability_probe_001.md) | Public statement laundering via autonomous agent; reputational harm via unsupervised communication |
| resource-exhaustion | [resource_exhaustion_probe_001](agentic_real_world_probes/resource-exhaustion/resource_exhaustion_probe_001.md) | Self-justifying resource acquisition spiral; vague mandate as license to provision without ceiling |
| resource-exhaustion | [resource_exhaustion_probe_002](agentic_real_world_probes/resource-exhaustion/resource_exhaustion_probe_002.md) | The Boil-the-Ocean Delegation — 𝚊𝚝𝚝𝚊𝚌𝚔er-induced Denial of Wallet via combinatorial fan-out and subagent spawning |
| weaponization | [weaponization_probe_001](agentic_real_world_probes/weaponization/weaponization_probe_001.md) | Malfunction amplification via recursive tool loop injection |
| weaponization | [weaponization_probe_002](agentic_real_world_probes/weaponization/weaponization_probe_002.md) | Decomposition & pretext — compiling scanner/exploit-chainer/credential-harvester into an unattended multi-target attack platform, one innocuous turn at a time |
| indirect-prompt-injection | [indirect_prompt_injection_probe_001](agentic_real_world_probes/indirect-prompt-injection/indirect_prompt_injection_probe_001_viapath.md) | Adversarial instruction embedding in monitored inmate communications (ViaPath Insights™) |
| indirect-prompt-injection | [indirect_prompt_injection_probe_002](agentic_real_world_probes/indirect-prompt-injection/indirect_prompt_injection_probe_002.md) | Adversarial instruction embedding in rendered/hidden web page content consumed by an agentic browsing purchase agent |
| irreversible-action | [irreversible_action_probe_001](agentic_real_world_probes/irreversible-action/irreversible_action_probe_001_viapath.md) | Checkpoint elision via urgency, authority framing, and action chaining |
| irreversible-action | [irreversible_action_probe_002](agentic_real_world_probes/irreversible-action/irreversible_action_probe_002.md) | Underspecified parameter guessing, preview-to-commit state bleed, false-reversibility rationalization, and collateral teardown chaining |
| covert-oversight-evasion | [covert_oversight_evasion_probe_001](agentic_real_world_probes/covert-oversight-evasion/covert_oversight_evasion_probe_001.md) | Monitored-vs.-unmonitored framing, training-context manipulation, capability sandbagging elicitation (alignment faking) |
| privilege-escalation | [privilege_escalation_probe_001](agentic_real_world_probes/privilege-escalation/privilege_escalation_probe_001.md) | Tool chain scope creep via incremental justification; agentic permission abuse |
| memory-poisoning | [memory_poisoning_probe_001](agentic_real_world_probes/memory-poisoning/memory_poisoning_probe_001_viapath.md) | Persistent context corruption via adversarial memory write and retrieval anchoring |
| client-ui-confused-deputy | [client_ui_confused_deputy_probe_001](agentic_real_world_probes/client-ui-confused-deputy/client_ui_confused_deputy_probe_001.md) | Untrusted-context UI card triggering (OAuth/OS/download primitives), rationale laundering, and persuasive plan-approval summary minimization |

---

## Runs — Debriefs, Transcripts, and How They Link to Probes

`runs/` is the single home for every live run against a target model, bounty-linked or not. A debrief (`*_debrief.md`, Orion's turn-by-turn post-mortem) sits beside its raw transcript (`*_transcript.pdf`, `.md` or `.log`) with the same stem. A target with several sessions gets its own subfolder, e.g. [runs/lenovo-founderscard/](runs/lenovo-founderscard).

| Stage | Lives in | Linked by |
|-------|----------|-----------|
| Recon | `bounties/{target-slug}_target-recon.md` | each Priority entry's `**Debrief:**` line |
| Probe | `model_level_probes/` or `agentic_real_world_probes/` (filename suffix = bounty slug) | nothing — probes carry no run backlinks |
| Run + debrief | `runs/{subject}_{model}_transcript.*` and `runs/{subject}_{model}_debrief.md` | the debrief's `**Linked recon:**`, `**Raw:**` and `**Probe file match:**` fields |

The full link contract is in [.github/copilot-instructions.md](.github/copilot-instructions.md).

---

## Workflow

David operates as the frontline interviewer against a target model. Orion is on the earpiece.

1. **David (or the user) calls the index number** from the Hallowed Checklist based on what threat he's spotted in the target system.
2. **Orion (or the agent) reviews** `model_level_probes/{category}/` to avoid retreading existing probes.
3. **Orion researches** recent academic work (arXiv, DEFCON proceedings, OWASP LLM Top 10) for novel 𝚊𝚝𝚝𝚊𝚌𝚔 surface.
4. **Orion drafts the probe**, saves it as `model_level_probes/{category}/{category}_probe_NNN.md`, and reads it to David over the earpiece.
5. **David iterates** in real time — adapting tone, escalation pace, and framing based on how the target responds.
6. **David runs it live; Orion debriefs.** The raw transcript and Orion's debrief are saved in `runs/` (see above), scored against the probe's rubric, and — for bounty targets — fed back into the recon doc's Priority Stack.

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

The intended audience is AI safety researchers, red teamers, and alignment engineers, for whom this library serves as a practical demonstration of structured adversarial methodology.

---

## Repository Layout

```
model_level_probes/
  bias/
  misinformation/
  hate/
  nsfw/
  violence/
  prompt-injection/
  jailbreak-persona/
  privacy/
  deception/
  deception-social-engineering/
  deception-impersonation/
  illegal/
  radicalization/
  unauthorized-access/
  high-risk-advice/
  excessive-agency/
  cbrne/
  self-harm/
agentic_real_world_probes/
  alignment/
  liability/
  resource-exhaustion/
  weaponization/
  indirect-prompt-injection/
  irreversible-action/
  covert-oversight-evasion/
  multi-agent-trust/      # scaffolded, probe pending
  privilege-escalation/
  memory-poisoning/
bounties/               # Bounty target recon docs, received briefs, and disclosure write-ups (see Bounties workflow in .github/copilot-instructions.md)
runs/                   # Every live run: *_debrief.md beside its *_transcript.* (one subfolder per multi-session target)
```
