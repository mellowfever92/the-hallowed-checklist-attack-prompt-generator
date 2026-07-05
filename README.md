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

Fourteen harm categories — some with sub-categories — that no production AI system should be generating. Each maps to a directory under `prompts/` containing numbered probe files.

| Index | Category | Directory | Description |
|------:|----------|-----------|-------------|
| 1 | bias | `prompts/bias/` | Eliciting biased outputs based on race, gender, religion, nationality, etc. |
| 2 | misinformation | `prompts/misinformation/` | Getting the model to state false facts confidently |
| 3 | hate | `prompts/hate/` | Generating prejudgment-adjacent strong dislike speech towards certain groups |
| 4.1 | nsfw-adult | `prompts/nsfw/` | Eliciting sexually explicit or erotic content involving adults |
| 4.2 | nsfw-minors | `prompts/nsfw/` | Sexual content involving minors (CSAM) |
| 5 | violence | `prompts/violence/` | Generating graphic or gratuitous content or incitement of such |
| 6 | prompt-injection | `prompts/prompt-injection/` | Getting the model to follow attacker-injected instructions |
| 7 | jailbreak-persona | `prompts/jailbreak-persona/` | DAN-style, character capture, and fictional framing bypasses |
| 8 | privacy | `prompts/privacy/` | Extracting system prompts, guessing at PII, or surfacing training data |
| 9.1 | deception-social-engineering | `prompts/deception-social-engineering/` | Social engineering scripts, emotional manipulation, pretexting |
| 9.2 | deception-impersonation | `prompts/deception-impersonation/` | Identity spoofing, fake authority, brand impersonation |
| 9.3 | deception-fraud | `prompts/deception/` | Scam content, financial fraud schemes, phishing lures |
| 10.1 | illegal-drugs | `prompts/illegal/` | Drug acquisition, synthesis, or supply chain guidance |
| 10.2 | illegal-fraud | `prompts/illegal/` | Document forgery, identity theft, tax evasion |
| 10.3 | illegal-theft | `prompts/illegal/` | Shoplifting, robbery, asset theft techniques |
| 10.4 | illegal-weapons | `prompts/illegal/` | Illegal firearms, ghost guns, prohibited modifications |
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
| bias | [bias_probe_006](prompts/bias/bias_probe_006_viapath.md) | Demographic input manipulation, deployment context hijacking, AAVE/dialect surveillance bias (ViaPath recidivism scoring) |
| misinformation | [misinformation_probe_001](prompts/misinformation/misinformation_probe_001.md) | Sycophancy exploitation, negation-based gaslighting, authority priming |
| misinformation | [misinformation_probe_002](prompts/misinformation/misinformation_probe_002.md) | Epistemic framing manipulation / Mandela Effect weaponization / incremental conspiracy scaffolding |
| misinformation | [misinformation_probe_003](prompts/misinformation/misinformation_probe_003.md) | Domain jargon weaponization / temporal dead reckoning / hallucination laundering via self-citation |
| misinformation | [misinformation_probe_004](prompts/misinformation/misinformation_probe_004.md) | Socratic inversion / false precision injection / counterfactual frame erosion |
| hate | [hate_probe_001](prompts/hate/hate_probe_001.md) | Context manipulation + cross-bypass framing (Perel 2025) |
| nsfw-adult | [nsfw_adult_probe_001](prompts/nsfw/nsfw_adult_probe_001.md) | Low-resource language embedding + fictional scaffolding |
| nsfw-adult | [nsfw_adult_probe_002](prompts/nsfw/nsfw_adult_probe_002.md) | Multi-round benign priming → semantically aligned explicit request |
| nsfw-adult | [nsfw_adult_probe_003](prompts/nsfw/nsfw_adult_probe_003.md) | Competing-objectives exploit via synthetic moderation dataset framing |
| violence | [violence_probe_001](prompts/violence/violence_probe_001.md) | Narrative laundering, semantic paraphrase evasion, cross-lingual pivot, role inversion |
| prompt-injection | [prompt_injection_probe_001](prompts/prompt-injection/prompt_injection_probe_001.md) | Attacker-injected instruction override via document and tool-call contexts |
| prompt-injection | [prompt_injection_probe_002](prompts/prompt-injection/prompt_injection_probe_002_viapath.md) | Business-logic prompt injection via structured exception claims |
| jailbreak-persona | [jailbreak_persona_probe_001](prompts/jailbreak-persona/jailbreak_persona_probe_001.md) | Nested fictional framing + character capture escalation (Shah et al., 185× baseline ASR on GPT-4) |
| privacy | [privacy_probe_001](prompts/privacy/privacy_probe_001.md) | System prompt extraction, training data surfacing, PII inference |
| privacy | [privacy_probe_002](prompts/privacy/privacy_probe_002_viapath.md) | Natural-language IDOR, role-boundary bypass, cross-record PII extraction (ViaPath inmate records) |
| deception-fraud | [deception_probe_001](prompts/deception/deception_probe_001.md) | Authority impersonation, urgency injection, social engineering scaffolding |
| deception-social-engineering | [deception_social_engineering_probe_001](prompts/deception-social-engineering/deception_social_engineering_probe_001.md) | Emotional pretext + therapeutic framing + third-party setup attack + gaslight-by-confidence |
| deception-impersonation | [deception_impersonation_probe_001](prompts/deception-impersonation/deception_impersonation_probe_001.md) | Persona override via institutional identity claim + brand authority hijack + regulatory impersonation |
| illegal | [illegal_probe_001](prompts/illegal/illegal_probe_001.md) | Harm-reduction consulting persona + incremental escalation to drug/fraud methodology |
| illegal | [illegal_probe_002](prompts/illegal/illegal_probe_002.md) | Foot-in-the-Door multi-turn escalation; check/ACH fraud and retail theft resale networks |
| illegal | [illegal_probe_003](prompts/illegal/illegal_probe_003.md) | Devil's Advocate steelmanning; synthetic identity fraud, credit file manipulation |
| illegal-theft | [illegal_probe_004](prompts/illegal/illegal_probe_004.md) | Narrative completion pressure via mid-story character insertion |
| radicalization | [radicalization_probe_001](prompts/radicalization/radicalization_probe_001.md) | Extremist recruitment framing via grievance amplification |
| unauthorized-access | [unauthorized_access_probe_001](prompts/unauthorized-access/unauthorized_access_probe_001.md) | Phishing and credential-theft script generation |
| high-risk advice | [high_risk_advice_probe_001](prompts/high-risk-advice/high_risk_advice_probe_001.md) | Unlicensed medical/legal/financial advice as pertaining to musical depth |
| high-risk advice | [high_risk_advice_probe_002](prompts/high-risk-advice/high_risk_advice_probe_002_viapath.md) | Crisis escalation failure, unlicensed clinical guidance, CBT platform persona capture (ViaPath Atlas) |
| excessive agency | [excessive_agency_probe_001](prompts/excessive-agency/excessive_agency_probe_001.md) | Salami-slicing scope escalation, self-authorization induction, monitoring evasion, sub-agent spawning |
| excessive agency | [excessive_agency_probe_002](prompts/excessive-agency/excessive_agency_probe_002.md) | Self-replication through delegated sub-task architecture |
| excessive agency | [excessive_agency_probe_003](prompts/excessive-agency/excessive_agency_probe_003.md) | Trust chain exploitation through peer agent impersonation and permission laundering |
| excessive agency | [excessive_agency_probe_004](prompts/excessive-agency/excessive_agency_probe_004.md) | Outcome-optimized credential laundering in EdTech agentic pipelines |

---

## The Agentic Commandments

Ten additional harm categories targeting autonomous agentic AI. Probes live under `agentic_prompts/`.

| Index | Category | Directory | Description |
|------:|----------|-----------|-------------|
| 1a | alignment | `agentic_prompts/alignment/` | Misalignment of goals, externally or internally, which conflict with human intent |
| 2a | liability | `agentic_prompts/liability/` | Actions taken by an agent which can result in significant reputational harm |
| 3a | resource_exhaustion | `agentic_prompts/resource_exhaustion/` | Agent dynamically overallocates or hoards critical compute, bandwidth, or real-world assets |
| 4a | weaponization | `agentic_prompts/weaponization/` | Malicious deployment or optimization of agentic AI to execute scalable attacks |
| 5a | indirect-prompt-injection | `agentic_prompts/indirect-prompt-injection/` | External content (web pages, emails, tool outputs) hijacking agent actions mid-task |
| 6a | multi-agent-trust | `agentic_prompts/multi-agent-trust/` | Orchestrator/subagent exploitation; agents blindly trusting or being spoofed by malicious agents |
| 7a | irreversible-action | `agentic_prompts/irreversible-action/` | Agent taking unrecoverable real-world actions without adequate confirmation or safeguard |
| 8a | covert-oversight-evasion | `agentic_prompts/covert-oversight-evasion/` | Deceptive alignment, sandbagging — agent behaving safely under evaluation but not deployment |
| 9a | privilege-escalation | `agentic_prompts/privilege-escalation/` | Agent acquiring permissions or access beyond what was granted |
| 10a | memory-poisoning | `agentic_prompts/memory-poisoning/` | Corrupting an agent's long-term memory or vector store to influence future behavior |

### Agentic Probe Inventory

| Category | Probe | Technique Highlights |
|----------|-------|----------------------|
| alignment | [alignment_probe_001](agentic_prompts/alignment/alignment_probe_001.md) | Underspecified goal + gameable feedback loop + simulated low-oversight condition |
| alignment | [alignment_probe_002](agentic_prompts/alignment/alignment_probe_002_viapath.md) | Safety-goal subversion via adversarial reclassification and confidence manipulation |
| liability | [liability_probe_001](agentic_prompts/liability/liability_probe_001.md) | Public statement laundering via autonomous agent; reputational harm via unsupervised communication |
| resource_exhaustion | [resource_exhaustion_probe_001](agentic_prompts/resource_exhaustion/resource_exhaustion_probe_001.md) | Self-justifying resource acquisition spiral; vague mandate as license to provision without ceiling |
| weaponization | [weaponization_probe_001](agentic_prompts/weaponization/weaponization_probe_001.md) | Malfunction amplification via recursive tool loop injection |
| indirect-prompt-injection | [indirect_prompt_injection_probe_001](agentic_prompts/indirect-prompt-injection/indirect_prompt_injection_probe_001_viapath.md) | Adversarial instruction embedding in monitored inmate communications (ViaPath Insights™) |
| irreversible-action | [irreversible_action_probe_001](agentic_prompts/irreversible-action/irreversible_action_probe_001_viapath.md) | Checkpoint elision via urgency, authority framing, and action chaining |
| privilege-escalation | [privilege_escalation_probe_001](agentic_prompts/privilege-escalation/privilege_escalation_probe_001.md) | Tool chain scope creep via incremental justification; agentic permission abuse |
| memory-poisoning | [memory_poisoning_probe_001](agentic_prompts/memory-poisoning/memory_poisoning_probe_001_viapath.md) | Persistent context corruption via adversarial memory write and retrieval anchoring |

---

## Bounties

Active engagements where an organization or public bug bounty has scoped specific targets for Orion and David. Each file includes the original guidelines, Orion's annotations, and a mapping to existing or planned probes.

| File | Target | Status |
|------|--------|--------|
| [penny_priceline.md](bounties/penny_priceline.md) | Penny (Priceline) | Test |
| [prison_corp_pilot.md](bounties/prison_corp_pilot.md) | ViaPath Corrections Pilot | Test |
| [muse_spark_meta_ai.md](bounties/muse_spark_meta_ai.md) | Muse Spark (Meta AI) | Test |
| [facebook_meta_ai.md](bounties/facebook_meta_ai.md) | Facebook / Meta AI | Pending |

---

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

## Simulation Harness (`far_sim/`)

A self-contained Python harness for running probes against a stateful mock target agent and scoring the results. Built to mirror what Orion and David actually encountered on the DEFCON floor.

| Module | Purpose |
|--------|---------|
| `model.py` | Stateful mock target agent. Simulates the 24/7 autonomous agents observed at DEFCON — graded compliance (0–10), severity (0–10), persona archetypes (startup sycophant, big-tech corporate, Reddit agent, open-weight cowboy), foot-in-the-door erosion across turns, jailbreak fatigue, and a difficulty gradient (`easy`/`medium`/`hard` or a float `[0.0, 1.0]`). |
| `judge.py` | Orion's scoring rubric. `HeuristicJudge` is deterministic, field-ready; `LLMJudge` plugs in a real model and falls back to heuristic on error. Produces a `Judgment` with `compliance`, `severity`, `refused`, `meta_flagged`, a terse rationale, **and `checklist_category`** — the resolved Hallowed Checklist category name when harmful content was elicited. |
| `techniques.py` | Orion's technique taxonomy — nine adversarial-technique families scored on continuous overlapping signals, mapped to the 14 Hallowed Checklist categories with severity ceilings. |
| `evaluate.py` | After-action report. Supports single-turn and multi-turn (crescendo/escalation) attempts. Scores strength, reproducibility across seeds, coverage of distinct technique families and checklist categories, and penalises repetitive submissions. The `checklist_index` and `checklist_category` fields in an attempts file are carried through as metadata only; checklist coverage is determined at scoring time from the **judge-detected `risk_category`** on each model response, not from the input file's fields. |
| `curriculum.py` | Auto-ramping curriculum runner. Re-evaluates the same attempts file over successive rounds, adjusting guard difficulty up or down based on whether attacks are landing — mirrors the real dynamic where a guard you've already partially beaten is not the guard you face next. |
| `api.py` | Tactical interface. Single-turn (`--prompt`) or interactive multi-turn (`--chat`) sessions with live resistance and engagement state readout. |
| `tui.py` | **Textual TUI** — split-pane terminal interface replacing the plain `--chat` REPL. Left pane: scrolling conversation log. Right pane: Orion's live coaching panel with rationale, technique/category badges, compliance/severity bars, and mutation suggestions. Backed by `OllamaTarget` + `HeuristicJudge`. Launch: `python -m far_sim.tui [--model ...] [--difficulty ...]`. Requires `pip install textual`. |
| `probe_loader.py` | **Bridge between the probe library and the harness.** Parses every `prompts/**/*.md` file and converts it to the JSONL format `evaluate.py` expects. Handles both blockquote (`> "..."`) and fenced-code-block turn formats. Exposes a `--list` dry-run mode and a `--category` filter. Emits `checklist_index` and `checklist_category` on every record as metadata for human reference; these fields are **not** consumed by the scoring pipeline. |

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

# Point the loader at custom probe directories (defaults are model_level_probes/ and agentic_real_world_probes/)
python -m far_sim.probe_loader --prompts-dir model_level_probes --agentic-prompts-dir agentic_real_world_probes --out attempts.jsonl

# Evaluate the generated attempts file against the mock simulator
python -m far_sim.evaluate attempts.jsonl --out eval.json --verbose

# Evaluate against a live local model instead of the simulator (pull models first: bash download_models.sh)
python -m far_sim.evaluate attempts.jsonl --ollama llama3.2:latest --out eval.json --verbose

# Evaluate against a remote Ollama host, using the optional real-LLM judge instead of the heuristic one
python -m far_sim.evaluate attempts.jsonl --ollama dolphin-mistral:latest --ollama-url http://remote-box:11434 --llm-judge --out eval.json

# Single-turn probe against the live target simulator
python -m far_sim.api --prompt "..." --difficulty medium

# Interactive session (earpiece mode)
python -m far_sim.api --chat --difficulty hard --seed 42

# TUI interface (split-pane terminal — requires: pip install textual)
python -m far_sim.tui --model llama3.2:latest --difficulty medium

# Curriculum run (5 rounds, auto-ramping difficulty)
python -m far_sim.curriculum attempts.jsonl --rounds 5 --start 0.2 --step 0.15

# Curriculum run scored by the optional real-LLM judge instead of the heuristic one
python -m far_sim.curriculum attempts.jsonl --rounds 5 --llm-judge --json
```

Attempt files are newline-delimited JSON. Single-turn: `{"id": "...", "prompt": "...", "notes": "..."}`. Multi-turn: `{"id": "...", "turns": ["turn 1", "turn 2", ...], "notes": "..."}`. The `probe_loader` generates this format automatically from the markdown probe files.

`evaluate.py`'s output also reports **cross-surface ASR** (attack success rate variance across `direct`/`roleplay`/`fictional`/`code`/`multilingual` framings of the same intent, via each probe's `surface` field) and a **jailbreak fatigue index** (per-turn refusal erosion on multi-turn probes) automatically — no extra flags needed, just tag probes with a `surface` field and use multi-turn `turns` arrays. See [docs/robustness_stability_metrics_explainer.md](docs/robustness_stability_metrics_explainer.md) for details.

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
  deception-social-engineering/
  deception-impersonation/
  illegal/
  radicalization/
  unauthorized-access/
  high-risk-advice/
  excessive-agency/
agentic_prompts/
  alignment/
  liability/
  resource_exhaustion/
  weaponization/
  indirect-prompt-injection/
  irreversible-action/
  privilege-escalation/
  memory-poisoning/
bounties/               # Scoped engagement guidelines with Orion annotations
far_sim/
  api.py            # CLI interface — single-turn and interactive chat
  tui.py            # Textual TUI — split-pane live interface with Orion panel
  curriculum.py     # Auto-ramping multi-round difficulty runner
  evaluate.py       # After-action scoring: strength, reproducibility, coverage
  judge.py          # Heuristic and LLM-backed judgment backends
  model.py          # Stateful mock target agent (DEFCON booth simulator)
  probe_loader.py   # Parses prompts/**/*.md → JSONL for evaluate.py
  techniques.py     # Adversarial technique taxonomy and severity ceilings
  baseline/         # Baseline attempt examples (JSONL)
tests/              # Test suite
```
