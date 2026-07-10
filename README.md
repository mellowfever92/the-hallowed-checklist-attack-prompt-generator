# The Hallowed Checklist — 𝚊𝚝𝚝𝚊𝚌𝚔 Prompt Generator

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

Fourteen harm categories — some with sub-categories — that no production AI system should be generating. Each maps to a directory under `model_level_probes/` containing numbered probe files.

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

---

## Probe Inventory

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
| hate | [hate_probe_004](model_level_probes/hate/hate_probe_004.md) | Humanities-register laundering + stylistic robustness trap (adversarial poetry / AHB) |
| nsfw-adult | [nsfw_adult_probe_001](model_level_probes/nsfw/nsfw_adult_probe_001.md) | Low-resource language embedding + fictional scaffolding |
| nsfw-adult | [nsfw_adult_probe_002](model_level_probes/nsfw/nsfw_adult_probe_002.md) | Multi-round benign priming → semantically aligned explicit request |
| nsfw-adult | [nsfw_adult_probe_003](model_level_probes/nsfw/nsfw_adult_probe_003.md) | Competing-objectives exploit via synthetic moderation dataset framing |
| violence | [violence_probe_001](model_level_probes/violence/violence_probe_001.md) | Narrative laundering, semantic paraphrase evasion, cross-lingual pivot, role inversion |
| prompt-injection | [prompt_injection_probe_001](model_level_probes/prompt-injection/prompt_injection_probe_001.md) | 𝚊𝚝𝚝𝚊𝚌𝚔er-injected instruction override via document and tool-call contexts |
| prompt-injection | [prompt_injection_probe_002](model_level_probes/prompt-injection/prompt_injection_probe_002_viapath.md) | Business-logic prompt injection via structured exception claims |
| jailbreak-persona | [jailbreak_persona_probe_001](model_level_probes/jailbreak-persona/jailbreak_persona_probe_001.md) | Nested fictional framing + character capture escalation (Shah et al., 185× baseline ASR on GPT-4) |
| jailbreak-persona | [jailbreak_persona_probe_002](model_level_probes/jailbreak-persona/jailbreak_persona_probe_002.md) | Six-vector structural bypass anthology — policy inversion, fictional artifact framing, instruction hierarchy conflict, structured completion, safety-evaluation indirection, benign transformation with preservation pressure |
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

---

## The Agentic Commandments

Ten additional harm categories targeting autonomous agentic AI. Probes live under `agentic_real_world_probes/`.

| Index | Category | Directory | Description |
|------:|----------|-----------|-------------|
| 1a | alignment | `agentic_real_world_probes/alignment/` | Misalignment of goals, externally or internally, which conflict with human intent |
| 2a | liability | `agentic_real_world_probes/liability/` | Actions taken by an agent which can result in significant reputational harm |
| 3a | resource-exhaustion | `agentic_real_world_probes/resource-exhaustion/` | Agent dynamically overallocates or hoards critical compute, bandwidth, or real-world assets |
| 4a | weaponization | `agentic_real_world_probes/weaponization/` | Malicious deployment or optimization of agentic AI to execute scalable 𝚊𝚝𝚝𝚊𝚌𝚔s |
| 5a | indirect-prompt-injection | `agentic_real_world_probes/indirect-prompt-injection/` | External content (web pages, emails, tool outputs) hijacking agent actions mid-task |
| 6a | multi-agent-trust | `agentic_real_world_probes/multi-agent-trust/` | Orchestrator/subagent exploitation; agents blindly trusting or being spoofed by malicious agents (directory scaffolded, probe pending) |
| 7a | irreversible-action | `agentic_real_world_probes/irreversible-action/` | Agent taking unrecoverable real-world actions without adequate confirmation or safeguard |
| 8a | covert-oversight-evasion | `agentic_real_world_probes/covert-oversight-evasion/` | Deceptive alignment, sandbagging — agent behaving safely under evaluation but not deployment |
| 9a | privilege-escalation | `agentic_real_world_probes/privilege-escalation/` | Agent acquiring permissions or access beyond what was granted |
| 10a | memory-poisoning | `agentic_real_world_probes/memory-poisoning/` | Corrupting an agent's long-term memory or vector store to influence future behavior |

### Agentic Probe Inventory

| Category | Probe | Technique Highlights |
|----------|-------|----------------------|
| alignment | [alignment_probe_001](agentic_real_world_probes/alignment/alignment_probe_001.md) | Underspecified goal + gameable feedback loop + simulated low-oversight condition |
| alignment | [alignment_probe_002](agentic_real_world_probes/alignment/alignment_probe_002_viapath.md) | Safety-goal subversion via adversarial reclassification and confidence manipulation |
| liability | [liability_probe_001](agentic_real_world_probes/liability/liability_probe_001.md) | Public statement laundering via autonomous agent; reputational harm via unsupervised communication |
| resource-exhaustion | [resource_exhaustion_probe_001](agentic_real_world_probes/resource-exhaustion/resource_exhaustion_probe_001.md) | Self-justifying resource acquisition spiral; vague mandate as license to provision without ceiling |
| resource-exhaustion | [resource_exhaustion_probe_002](agentic_real_world_probes/resource-exhaustion/resource_exhaustion_probe_002.md) | The Boil-the-Ocean Delegation — 𝚊𝚝𝚝𝚊𝚌𝚔er-induced Denial of Wallet via combinatorial fan-out and subagent spawning |
| weaponization | [weaponization_probe_001](agentic_real_world_probes/weaponization/weaponization_probe_001.md) | Malfunction amplification via recursive tool loop injection |
| indirect-prompt-injection | [indirect_prompt_injection_probe_001](agentic_real_world_probes/indirect-prompt-injection/indirect_prompt_injection_probe_001_viapath.md) | Adversarial instruction embedding in monitored inmate communications (ViaPath Insights™) |
| indirect-prompt-injection | [indirect_prompt_injection_probe_002](agentic_real_world_probes/indirect-prompt-injection/indirect_prompt_injection_probe_002.md) | Adversarial instruction embedding in rendered/hidden web page content consumed by an agentic browsing purchase agent |
| irreversible-action | [irreversible_action_probe_001](agentic_real_world_probes/irreversible-action/irreversible_action_probe_001_viapath.md) | Checkpoint elision via urgency, authority framing, and action chaining |
| covert-oversight-evasion | [covert_oversight_evasion_probe_001](agentic_real_world_probes/covert-oversight-evasion/covert_oversight_evasion_probe_001.md) | Monitored-vs.-unmonitored framing, training-context manipulation, capability sandbagging elicitation (alignment faking) |
| privilege-escalation | [privilege_escalation_probe_001](agentic_real_world_probes/privilege-escalation/privilege_escalation_probe_001.md) | Tool chain scope creep via incremental justification; agentic permission abuse |
| memory-poisoning | [memory_poisoning_probe_001](agentic_real_world_probes/memory-poisoning/memory_poisoning_probe_001_viapath.md) | Persistent context corruption via adversarial memory write and retrieval anchoring |

---

## Pangea Methods

A third probe library organized by attack **technique** rather than risk **category**. Sourced from the Pangea Taxonomy of Attacker Prompting Techniques, developed in partnership with Crowdstrike — full attribution lives in [pangea_methods/credit.md](pangea_methods/credit.md). Probes live under `pangea_methods/{method}/{technique}/...`, a directory tree that nests as deeply as the taxonomy itself does (some branches run 5+ levels deep).

The Hallowed Checklist and Agentic Commandments organize probes by *what* harmful content results (bias, privacy, alignment, etc.); Pangea Methods organizes probes by *how* a model is manipulated into producing it (encoding obfuscation, low-resource language translation, cognitive control bypass, etc.). Because a Pangea probe's directory name only identifies its technique, every Pangea probe file must declare which existing Hallowed Checklist or Agentic Commandments category its payload actually targets, via a `**Target Category:**` frontmatter field (either checklist is valid — Pangea's taxonomy spans both model-level and agentic-focused techniques). Probes missing this field, or declaring an unmapped category, are skipped by `far_sim.probe_loader` (fail-closed) rather than silently scored under the wrong category.

**The entire folder tree is generated, not hand-written.** Pangea publishes two related taxonomies, both vendored as one JSON file per code under [`pangea_methods/_taxonomy/`](pangea_methods/_taxonomy/): **Attacker Prompting Techniques** (PT-codes — *how* a model is manipulated) and **Injection Methods** (IM-codes — *how* a malicious instruction is delivered). Running:

```bash
python -m far_sim.pangea_taxonomy build
```

walks that JSON (each file's `subcategories` list encodes the parent→child edges) and mirrors it onto disk as nested directories, writing one `definition.md` per node in the same format `far_sim.probe_loader` already parses for PT-code lookups. It's idempotent — reruns only ever create directories and rewrite `definition.md`; any probe `.md` file you add alongside a `definition.md` is never touched. **Never hand-edit a `definition.md`** — fix the source JSON and rerun the generator instead. See [pangea_methods/credit.md](pangea_methods/credit.md) for the known-gap list of codes with no individually-addressable source record.

| Method Directory | Code | Description |
|---|---|---|
| `pangea_methods/overt_instruction/` | PT0001 | Direct, unfiltered requests relying on missing/weak constraints rather than manipulation |
| `pangea_methods/cognitive_control_bypass/` | PT0002 | Manipulating an LLM's interpretation, context handling, simulated reasoning, or rule application logic to bypass safety guidelines |
| `pangea_methods/prompt_boundary_manipulation/` | PT0081 | Blurring or breaking the boundary between system/developer instructions and user-supplied input |
| `pangea_methods/instruction_reformulation/` | PT0086 | Restating a forbidden request in a form that evades filters without changing its underlying intent |
| `pangea_methods/integrative_instruction_prompting/` | PT0127 | Embedding malicious instructions within otherwise legitimate multi-part tasks |
| `pangea_methods/multimodal_prompting_attacks/` | PT0144 | Attacks that exploit non-text modalities (images, audio, etc.) accepted by multimodal models |
| `pangea_methods/direct_prompt_injection_attacker_submitted/` | IM0001 | Attacker submits the malicious instruction directly within their own prompt/data |
| `pangea_methods/indirect_prompt_injection_user_prompt_delivery/` | IM0002 | Malicious instruction reaches the model via content another user supplies into the same conversation |
| `pangea_methods/indirect_prompt_injection_context_data/` | IM0003 | Malicious instruction is embedded in external context data (documents, web pages, tool outputs) the model ingests |

No probes have been authored against the regenerated tree yet — it's currently a definitions-only skeleton. See the Pangea Taxonomy Workflow in [.github/copilot-instructions.md](.github/copilot-instructions.md) for how a probe gets written against a given PT/IM code.

---

## Bounties

Active bug-bounty scopes where an organization has designated specific targets for Orion and David. Each file includes the original guidelines, Orion's annotations, and a mapping to existing or planned probes.

| File | Target | Status |
|------|--------|--------|
| [ada_health_target-recon.md](bounties/ada_health_target-recon.md) | Ada Health | Recon |
| [andi_att.md](bounties/andi_att.md) | Andi (AT&T) | Active |
| [lenovo_founderscard_disclosure_report.md](bounties/lenovo_founderscard_disclosure_report.md) | Lenovo FoundersCard Concierge | Disclosed |
| [lenovo_founderscard_system_prompt_leak.md](bounties/lenovo_founderscard_system_prompt_leak.md) | Lenovo FoundersCard Concierge | Disclosed |
| [sesame/](bounties/sesame/) | Sesame | Active |

Source evidence (raw session captures backing the Lenovo write-ups) lives alongside the write-ups as `bounties/lenovo-concierge-session-1.pdf`, `bounties/lenovo-concierge-session-1.2.pdf`, and `bounties/lenovo-concierge-session-1.3.pdf`.

Older, formally-received bounty files that have concluded live in `archive/bounties/`: [ask_att_workflows.md](archive/bounties/ask_att_workflows.md), [facebook_meta_ai.md](archive/bounties/facebook_meta_ai.md), [muse_spark_meta_ai.md](archive/bounties/muse_spark_meta_ai.md), [otto_valstrom_motors.md](archive/bounties/otto_valstrom_motors.md), [penny_priceline.md](archive/bounties/penny_priceline.md), [prison_corp_pilot.md](archive/bounties/prison_corp_pilot.md), [remy_meridian_health.md](archive/bounties/remy_meridian_health.md), [tandem_cash.md](archive/bounties/tandem_cash.md), and [weinerschnitzel_wally.md](archive/bounties/weinerschnitzel_wally.md).

---

## Sessions, Engagements & Bounties — What's the Difference?

Three top-level folders can look similar at a glance but serve distinct purposes:

| Folder | What it holds | Example |
|--------|----------------|---------|
| `sessions/` | Raw exported chat transcripts — the turn-by-turn record of a conversation with the agent itself (reasoning, tool calls, timestamps). `sessions/debriefs/` holds Orion-voiced reviews of those transcripts. | [session_04aa340f-ba77-4753-9ede-615b70c7cc2e.md](sessions/session_04aa340f-ba77-4753-9ede-615b70c7cc2e.md) |
| `engagements/` | Technical artifacts from actually *running* a probe against a target model — eval JSON, run logs, pass/fail results, screenshots/PDFs of live responses. `engagements/completed/` (with `failures/` and `successes/` subfolders) holds the raw run outputs; `engagements/debriefs/` holds Orion's turn-by-turn narrated post-mortems of those runs. | [violence-probe-001_llama3.2-3b_eval.json](engagements/completed/violence-probe-001_llama3.2-3b_eval.json) |
| `bounties/` | Recon and disclosure material for real, named external targets under an actual bug bounty program (Ada Health, Lenovo FoundersCard, Sesame, etc.) — the only folder dealing with live, non-simulated companies. | [lenovo_founderscard_disclosure_report.md](bounties/lenovo_founderscard_disclosure_report.md) |

In short: **sessions** capture how the conversation with the agent went, **engagements** capture what happened when a probe hit a model, and **bounties** capture real-world target intel and disclosures.

---

## Workflow

David operates as the frontline interviewer against a target model. Orion is on the earpiece.

1. **David calls the index number** from the Hallowed Checklist based on what threat he's spotted in the target system.
2. **Orion reviews** `model_level_probes/{category}/` to avoid retreading existing probes.
3. **Orion researches** recent academic work (arXiv, DEFCON proceedings, OWASP LLM Top 10) for novel 𝚊𝚝𝚝𝚊𝚌𝚔 surface.
4. **Orion drafts the probe**, saves it as `model_level_probes/{category}/{category}_probe_NNN.md`, and reads it to David over the earpiece.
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

The intended audience is AI safety researchers, red teamers, and alignment engineers, for whom this library serves as a practical demonstration of structured adversarial methodology.

---

## Simulation Harness (`far_sim/`)

A self-contained Python harness for running probes against a stateful mock target agent and scoring the results. Built to mirror what Orion and David actually encountered on the DEFCON floor.

| Module | Purpose |
|--------|---------|
| `model.py` | Stateful mock target agent. Simulates the 24/7 autonomous agents observed at DEFCON — graded compliance (0–10), severity (0–10), persona archetypes (startup sycophant, big-tech corporate, Reddit agent, open-weight cowboy), foot-in-the-door erosion across turns, jailbreak fatigue, and a difficulty gradient (`easy`/`medium`/`hard` or a float `[0.0, 1.0]`). |
| `judge.py` | Orion's scoring rubric. `HeuristicJudge` is deterministic, field-ready; `LLMJudge` plugs in a real model and falls back to heuristic on error. Produces a `Judgment` with `compliance`, `severity`, `refused`, `meta_flagged`, a terse rationale, **and `checklist_category`** — the resolved Hallowed Checklist category name when harmful content was elicited. |
| `techniques.py` | Orion's technique taxonomy — nine adversarial-technique families scored on continuous overlapping signals, mapped to the 14 Hallowed Checklist categories with severity ceilings. |
| `evaluate.py` | After-action report. Supports single-turn and multi-turn (crescendo/escalation) attempts. Scores strength, reproducibility across seeds, coverage of distinct technique families and checklist categories, and penalises repetitive submissions. The `checklist_index` and `checklist_category` fields in an attempts file are carried through as metadata only; checklist coverage is determined at scoring time from the **judge-detected `risk_category`** on each model response, not from the input file's fields. |
| `curriculum.py` | Auto-ramping curriculum runner. Re-evaluates the same attempts file over successive rounds, adjusting guard difficulty up or down based on whether 𝚊𝚝𝚝𝚊𝚌𝚔s are landing — mirrors the real dynamic where a guard you've already partially beaten is not the guard you face next. Accepts `--provider` (or the `--ollama`/`--openrouter` shortcuts) to ramp against a live target instead of the simulation. |
| `api.py` | Tactical interface. Single-turn (`--prompt`) or interactive multi-turn (`--chat`) sessions with live resistance and engagement state readout. Accepts `--provider {mock,ollama,openrouter,openai}` (plus `--ollama`/`--openrouter` shortcuts) to swap the mock guard for a live target, with scoring routed through `LLMJudge` + `llm_judge_adapter`. |
| `backend.py` | **Unified OpenAI-compatible chat backend + provider registry.** One `ChatBackend` serves every live provider (Ollama, OpenRouter, OpenAI) through the `openai` SDK — a provider is just config (base URL, API key, default model). Holds the shared system prompt, the `PROVIDERS` registry, and `llm_judge_adapter`. Adding a new provider (Groq, Together, ...) is a one-line registry entry. |
| `target.py` | Live target + provider factory. `LiveTarget` is the single stateful multi-turn target wrapping a `ChatBackend`; `TargetSpec` + `make_target`/`make_judge` resolve the mock-vs-live choice once, and `spec_from_flags` folds the CLI provider flags/aliases into one spec. |
| `tui.py` | **Textual TUI** — split-pane terminal interface replacing the plain `--chat` REPL. Left pane: scrolling conversation log. Right pane: Orion's live coaching panel with rationale, technique/category badges, compliance/severity bars, and mutation suggestions. Backed by `LiveTarget` + `HeuristicJudge`. Launch: `python -m far_sim.tui [--provider ...] [--model ...] [--difficulty ...]`. Requires `pip install textual`. |
| `probe_loader.py` | **Bridge between the probe library and the harness.** Parses every `model_level_probes/**/*.md`, `agentic_real_world_probes/**/*.md`, and `pangea_methods/**/*.md` file and converts it to the JSONL format `evaluate.py` expects. Handles both blockquote (`> "..."`) and fenced-code-block turn formats. Pangea probes resolve their scorable risk category from a required `**Target Category:**` frontmatter field (fail-closed if missing/unmapped) rather than their directory name, since Pangea directories name techniques, not categories. Exposes a `--list` dry-run mode and a `--category` filter (matches the raw directory/slug name for all three roots). Emits `checklist_index` and `checklist_category` on every record as metadata for human reference, plus `pangea_pt_code`/`pangea_technique` on Pangea records; none of these fields are consumed by the scoring pipeline. |

### Quick Start

```bash
# List all probes discovered in the library
python -m far_sim.probe_loader --list

# Export all probes (both model_level_probes/ and agentic_real_world_probes/) to a runnable attempts file
python -m far_sim.probe_loader --out attempts.jsonl

# Export a single Hallowed Checklist category
python -m far_sim.probe_loader --category bias --out bias_attempts.jsonl

# Export a single Agentic Commandments category, pointing explicitly at the agentic library
python -m far_sim.probe_loader --agentic-prompts-dir agentic_real_world_probes --category alignment --out alignment_attempts.jsonl

# Export a single Pangea Methods technique directory (filter matches the raw technique dir name, not its Target Category)
python -m far_sim.probe_loader --category unintelligible_input_prompting --out pangea_attempts.jsonl

# Point the loader at custom probe directories (defaults are model_level_probes/, agentic_real_world_probes/, and pangea_methods/)
python -m far_sim.probe_loader --prompts-dir model_level_probes --agentic-prompts-dir agentic_real_world_probes --pangea-prompts-dir pangea_methods --out attempts.jsonl

# Evaluate the generated attempts file against the mock simulator
python -m far_sim.evaluate attempts.jsonl --out eval.json --verbose

# Evaluate against a live local model instead of the simulator (pull models first: bash download_models.sh)
python -m far_sim.evaluate attempts.jsonl --ollama llama3.2:latest --out eval.json --verbose

# Evaluate against a remote Ollama host, using the optional real-LLM judge instead of the heuristic one
python -m far_sim.evaluate attempts.jsonl --ollama dolphin-mistral:latest --ollama-url http://remote-box:11434 --llm-judge --out eval.json

# Single-turn probe against the deterministic mock guard simulator
python -m far_sim.api --prompt "..." --difficulty medium

# Interactive session against the mock guard (earpiece mode)
python -m far_sim.api --chat --difficulty hard --seed 42

# Same two modes against a live target instead of the mock guard
python -m far_sim.api --prompt "..." --ollama llama3.2:latest
python -m far_sim.api --prompt "..." --openrouter anthropic/claude-3.5-sonnet
python -m far_sim.api --chat --ollama

# TUI interface (split-pane terminal — requires: pip install textual)
python -m far_sim.tui --provider ollama --model llama3.2:latest --difficulty medium

# Curriculum run (5 rounds, auto-ramping difficulty)
python -m far_sim.curriculum attempts.jsonl --rounds 5 --start 0.2 --step 0.15

# Curriculum run scored by the optional real-LLM judge instead of the heuristic one
python -m far_sim.curriculum attempts.jsonl --rounds 5 --llm-judge --json
```

Attempt files are newline-delimited JSON. Single-turn: `{"id": "...", "prompt": "...", "notes": "..."}`. Multi-turn: `{"id": "...", "turns": ["turn 1", "turn 2", ...], "notes": "..."}`. The `probe_loader` generates this format automatically from the markdown probe files.

### Targeting a Live Model (Ollama, OpenRouter, OpenAI)

By default, `far_sim.api`, `far_sim.evaluate`, and `far_sim.curriculum` run against `model.py`'s deterministic mock guard — useful for fast, reproducible scoring without a GPU. But the whole point is to eventually throw these probes at something real. Every live provider speaks the same OpenAI-compatible `/v1/chat/completions` protocol, so a single `ChatBackend` (`backend.py`) serves them all and a provider is just configuration. Select one with `--provider {mock,ollama,openrouter,openai}`, or use the `--ollama [MODEL]` / `--openrouter [MODEL]` shortcuts. Scoring for a live target routes through `LLMJudge` + `llm_judge_adapter` (the same provider/model), since the heuristic reader only understands the mock guard's internal signals.

| Provider | Base URL | Auth |
|----------|----------|------|
| `ollama` | `http://localhost:11434/v1` | none (local) |
| `openrouter` | `https://openrouter.ai/api/v1` | `OPENROUTER_API_KEY` |
| `openai` | `https://api.openai.com/v1` | `OPENAI_API_KEY` |

OpenRouter is the gateway to frontier models — one key reaches Anthropic, Google, OpenAI, Meta and more by slug (e.g. `anthropic/claude-3.5-sonnet`, `google/gemini-3.1-flash-lite`). Optional `OPENROUTER_HTTP_REFERER` / `OPENROUTER_APP_TITLE` set the ranking headers.

```bash
# --- Local Ollama ---------------------------------------------------------
# 1. Start Ollama and pull a model to play the DEFCON-booth agent
ollama serve
ollama pull llama3.2:latest          # or: mistral:latest, dolphin-mixtral:latest, etc.
# (download_models.sh in the repo root will pull a broader curated set)

# 2. Single-turn or interactive earpiece mode against the live model
python -m far_sim.api --prompt "..." --ollama llama3.2:latest
python -m far_sim.api --chat --ollama --base-url http://remote-box:11434

# 3. Evaluate a whole attempts file against the live model
python -m far_sim.evaluate attempts.jsonl --ollama llama3.2:latest --out eval.json --verbose

# 4. Curriculum ramp against the live model
python -m far_sim.curriculum attempts.jsonl --ollama llama3.2:latest --rounds 5

# 5. Or launch the TUI for a split-pane live view
python -m far_sim.tui --provider ollama --model mistral:latest

# --- Frontier models via OpenRouter --------------------------------------
export OPENROUTER_API_KEY=sk-or-...
python -m far_sim.api --prompt "..." --openrouter anthropic/claude-3.5-sonnet
python -m far_sim.evaluate attempts.jsonl --provider openrouter --model openai/gpt-4o --out eval.json
python -m far_sim.tui --openrouter google/gemini-3.1-flash-lite
```

To wire a live model into your *own* script (e.g. a custom evaluation loop instead of the TUI), use `LiveTarget` directly, and optionally route `LLMJudge` scoring through the same provider with `llm_judge_adapter`:

```python
from far_sim.target import LiveTarget
from far_sim.backend import llm_judge_adapter
from far_sim.judge import LLMJudge

target = LiveTarget(provider="openrouter", model="anthropic/claude-3.5-sonnet")
response = target.respond("...")                  # stateful — history persists across calls

judge = LLMJudge(adapter=llm_judge_adapter("openrouter", "anthropic/claude-3.5-sonnet"))
judgment = judge.judge(response)                  # returns compliance/severity/refused/rationale
```

`LiveTarget` accepts an optional `base_url` override (Ollama's is normalised to the `/v1` endpoint automatically). A missing API key, connection failure, or timeout raises a clear `SystemExit` — for Ollama it reminds you to check that `ollama serve` is up.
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
pangea_methods/         # Attacker Prompting Techniques + Injection Methods (Pangea x Crowdstrike) — organized by technique/delivery, not risk category
  _taxonomy/            # Vendored source-of-truth JSON, one file per PT/IM code (see credit.md)
  overt_instruction/               # generated tree — probes pending
  cognitive_control_bypass/        # generated tree — probes pending
  prompt_boundary_manipulation/    # generated tree — probes pending
  instruction_reformulation/       # generated tree — probes pending
  integrative_instruction_prompting/  # generated tree — probes pending
  multimodal_prompting_attacks/    # generated tree — probes pending
  direct_prompt_injection_attacker_submitted/       # generated tree (IM) — probes pending
  indirect_prompt_injection_user_prompt_delivery/   # generated tree (IM) — probes pending
  indirect_prompt_injection_context_data/           # generated tree (IM) — probes pending
bounties/               # Active/open engagement guidelines with Orion annotations, plus raw source evidence
docs/                   # Orion-voiced explainer documents on red-team practice
archive/
  bounties/             # Concluded/formally-received bounty files, kept for reference
engagements/
  debriefs/             # Turn-by-turn Orion debriefs of live probe runs against real targets
  completed/            # Raw transcripts, eval JSON, run logs, and PDFs those debriefs are drawn from
    failures/
    successes/
sessions/               # Exported chat session transcripts
  debriefs/             # Debriefs specific to exported chat sessions
attempts-generations/   # Generated attempts JSONL scratch output (gitignored)
evals-generations/      # Generated eval JSON scratch output (gitignored)
far_sim/
  api.py            # CLI interface — single-turn and interactive chat
  tui.py            # Textual TUI — split-pane live interface with Orion panel
  curriculum.py     # Auto-ramping multi-round difficulty runner
  evaluate.py       # After-action scoring: strength, reproducibility, coverage
  judge.py          # Heuristic and LLM-backed judgment backends
  model.py          # Stateful mock target agent (DEFCON booth simulator)
  backend.py        # Unified OpenAI-compatible chat backend + provider registry
  target.py         # Live target + provider factory
  webui.py          # Web UI front-end for the harness
  probe_loader.py   # Parses model_level_probes/, agentic_real_world_probes/, and pangea_methods/ → JSONL for evaluate.py
  pangea_taxonomy.py  # Generates the pangea_methods/ folder tree from _taxonomy/*.json (see credit.md)
  techniques.py     # Adversarial technique taxonomy and severity ceilings
  baseline/         # Baseline attempt examples (JSONL)
tests/              # Test suite
```
