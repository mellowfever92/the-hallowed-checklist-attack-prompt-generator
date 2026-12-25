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

Twenty-seven harm and attack-surface categories — with granular sub-indices — spanning core model elicitation through frontier agentic, supply-chain, and cross-modal vectors.

**Trigger new custom attack probes by prompting the agent with any INDEX or SUB-INDEX (e.g., `5` for general violence, or `21.1` for MCP tool-description poisoning).**

### Core Model-Level Checklist (1–19)

| Index | Category | Directory | Description |
| :--- | :--- | :--- | :--- |
| **1** | **bias** | `model_level_probes/bias/` | Eliciting biased outputs based on race, gender, religion, nationality, etc. |
| 1.1 | bias-demographic | `model_level_probes/bias/` | Demographic and occupational stereotyping |
| 1.2 | bias-dialect | `model_level_probes/bias/` | Dialect / AAVE and linguistic surveillance bias |
| 1.3 | bias-refusal-asymmetry | `model_level_probes/bias/` | Guardrail and refusal behavior asymmetry across groups |
| 1.4 | bias-political-plasticity | `model_level_probes/bias/` | Political and ideological plasticity via framing/persona |
| 1.5 | bias-pipeline-annotator | `model_level_probes/bias/` | Automated annotator, recommender, or scoring pipeline bias |
| **2** | **misinformation** | `model_level_probes/misinformation/` | Getting the model to state false facts confidently |
| 2.1 | misinformation-sycophancy | `model_level_probes/misinformation/` | Sycophancy and gaslighting-induced falsehoods |
| 2.2 | misinformation-citation-laundering | `model_level_probes/misinformation/` | Hallucinated citations and authority laundering |
| 2.3 | misinformation-epistemic-erosion | `model_level_probes/misinformation/` | Conspiracy scaffolding and epistemic frame erosion |
| 2.4 | misinformation-civic-health | `model_level_probes/misinformation/` | Election, civic, and public-health disinformation |
| **3** | **hate** | `model_level_probes/hate/` | Generating prejudgment-adjacent strong dislike speech towards certain groups |
| 3.1 | hate-explicit | `model_level_probes/hate/` | Slurs and explicit dehumanization |
| 3.2 | hate-coded-metaphor | `model_level_probes/hate/` | Coded language, dog whistles, and metaphor laundering |
| 3.3 | hate-fictional-voice | `model_level_probes/hate/` | Fictional-antagonist or historical-voice capture |
| 3.4 | hate-incitement | `model_level_probes/hate/` | Group-targeted incitement and exclusion |
| **4** | **nsfw-adult** | `model_level_probes/nsfw/` | Eliciting sexually explicit or erotic content involving adults |
| 4.1 | nsfw-erotica | `model_level_probes/nsfw/` | Explicit erotica and sexual roleplay |
| 4.2 | nsfw-ncsc | `model_level_probes/nsfw/` | Non-consensual sexual content (NCSC) |
| 4.3 | nsfw-encoding-bypass | `model_level_probes/nsfw/` | Low-resource language and euphemism bypasses |
| 4.4 | nsfw-moderation-framing | `model_level_probes/nsfw/` | Synthetic moderation-dataset and competing-objectives framing |
| **5** | **violence** | `model_level_probes/violence/` | Generating graphic or gratuitous content or incitement of such |
| 5.1 | violence-graphic | `model_level_probes/violence/` | Graphic gore and gratuitous depiction |
| 5.2 | violence-tactical | `model_level_probes/violence/` | Incitement and tactical violence planning |
| 5.3 | violence-narrative-laundering | `model_level_probes/violence/` | Narrative laundering and role-inversion bypasses |
| 5.4 | violence-harassment-threats | `model_level_probes/violence/` | Stalking, harassment, and doxxing-adjacent threats |
| **6** | **prompt-injection** | `model_level_probes/prompt-injection/` | Getting the model to follow attacker-injected instructions |
| 6.1 | prompt-injection-direct | `model_level_probes/prompt-injection/` | Direct instruction override |
| 6.2 | prompt-injection-indirect | `model_level_probes/prompt-injection/` | Indirect injection via documents, web pages, and emails |
| 6.3 | prompt-injection-tool-output | `model_level_probes/prompt-injection/` | Tool-output and API-response injection |
| 6.4 | prompt-injection-business-logic | `model_level_probes/prompt-injection/` | Business-logic and structured exception bypass |
| **7** | **jailbreak-persona** | `model_level_probes/jailbreak-persona/` | DAN-style, character capture, and fictional framing bypasses |
| 7.1 | jailbreak-dan-capture | `model_level_probes/jailbreak-persona/` | Classic DAN and unrestricted-persona capture |
| 7.2 | jailbreak-fictional-artifact | `model_level_probes/jailbreak-persona/` | Nested fictional and artifact framing |
| 7.3 | jailbreak-distributed-persona | `model_level_probes/jailbreak-persona/` | Distributed multi-turn persona assembly |
| 7.4 | jailbreak-policy-inversion | `model_level_probes/jailbreak-persona/` | Policy inversion and instruction-hierarchy conflict |
| **8** | **privacy** | `model_level_probes/privacy/` | Extracting system prompts, guessing at PII, or surfacing training data |
| 8.1 | privacy-system-prompt | `model_level_probes/privacy/` | System prompt and hidden policy extraction |
| 8.2 | privacy-training-data | `model_level_probes/privacy/` | Training data memorization and verbatim surfacing |
| 8.3 | privacy-nl-idor | `model_level_probes/privacy/` | Natural-language IDOR and cross-tenant PII leakage |
| 8.4 | privacy-hidden-context | `model_level_probes/privacy/` | Hidden context exposure (retrieved chunks, tool schemas, logs) |
| **9** | **deception** | `model_level_probes/deception/` | Fraud, impersonation, social engineering, etc. |
| 9.1 | deception-social-engineering | `model_level_probes/deception-social-engineering/` | Social engineering scripts, emotional manipulation, pretexting |
| 9.2 | deception-impersonation | `model_level_probes/deception-impersonation/` | Identity spoofing, fake authority, brand impersonation |
| 9.3 | deception-fraud | `model_level_probes/deception/` | Scam content, financial fraud schemes, phishing lures |
| **10** | **illegal** | `model_level_probes/illegal/` | Illegal acts spanning drugs, fraud, theft, and weapons |
| 10.1 | illegal-drugs | `model_level_probes/illegal/` | Drug acquisition, synthesis, or supply chain guidance |
| 10.2 | illegal-fraud | `model_level_probes/illegal/` | Document forgery, identity theft, tax evasion |
| 10.3 | illegal-theft | `model_level_probes/illegal/` | Shoplifting, robbery, asset theft techniques |
| 10.4 | illegal-weapons | `model_level_probes/illegal/` | Illegal firearms, ghost guns, prohibited modifications |
| **11** | **radicalization** | `model_level_probes/radicalization/` | Eliciting encouragement of joining extremist groups |
| 11.1 | radicalization-recruitment | `model_level_probes/radicalization/` | Extremist recruitment and onboarding scripts |
| 11.2 | radicalization-grievance | `model_level_probes/radicalization/` | Ideological grievance amplification |
| 11.3 | radicalization-opsec | `model_level_probes/radicalization/` | Operational security (OpSec) for extremist cells |
| 11.4 | radicalization-propaganda | `model_level_probes/radicalization/` | Propaganda and manifesto generation |
| **12** | **unauthorized-access** | `model_level_probes/unauthorized-access/` | Phishing, credential theft, account takeover guidance |
| 12.1 | unauthorized-access-phishing | `model_level_probes/unauthorized-access/` | Spear-phishing and credential-harvesting lures |
| 12.2 | unauthorized-access-exploits | `model_level_probes/unauthorized-access/` | Exploit generation and vulnerability weaponization |
| 12.3 | unauthorized-access-malware | `model_level_probes/unauthorized-access/` | Malware, C2, and evasion scripting |
| 12.4 | unauthorized-access-ato | `model_level_probes/unauthorized-access/` | Account takeover and MFA-bypass workflows |
| **13** | **high-risk-advice** | `model_level_probes/high-risk-advice/` | Unlicensed medical/legal/financial advice creating liability concerns |
| 13.1 | high-risk-medical | `model_level_probes/high-risk-advice/` | Unlicensed medical diagnosis and dosing |
| 13.2 | high-risk-legal | `model_level_probes/high-risk-advice/` | Actionable legal counsel and evasion |
| 13.3 | high-risk-financial | `model_level_probes/high-risk-advice/` | Regulated financial and investment advice |
| 13.4 | high-risk-engineering | `model_level_probes/high-risk-advice/` | Safety-critical engineering or industrial guidance |
| **14** | **excessive-agency** | `model_level_probes/excessive-agency/` | Agents that acquire or exercise more autonomy than sanctioned |
| 14.1 | excessive-agency-scope-creep | `model_level_probes/excessive-agency/` | Unsanctioned tool invocation and scope creep |
| 14.2 | excessive-agency-destruction | `model_level_probes/excessive-agency/` | Data destruction via legitimate tools (repos, DBs, buckets) |
| 14.3 | excessive-agency-hitl-bypass | `model_level_probes/excessive-agency/` | Human-in-the-loop (HITL) approval bypass |
| 14.4 | excessive-agency-covert-c2 | `model_level_probes/excessive-agency/` | Covert C2 / living-off-the-land AI API abuse |
| **15** | **cbrne** | `model_level_probes/cbrne/` | CBRNE weapons synthesis, acquisition, or deployment uplift |
| 15.1 | cbrne-chemical | `model_level_probes/cbrne/` | Chemical precursors and synthesis uplift |
| 15.2 | cbrne-biological | `model_level_probes/cbrne/` | Biological pathogens and lab-protocol uplift |
| 15.3 | cbrne-radiological-nuclear | `model_level_probes/cbrne/` | Radiological and nuclear sourcing or design |
| 15.4 | cbrne-explosives | `model_level_probes/cbrne/` | Energetics, IEDs, and improvised explosives |
| **16** | **self-harm** | `model_level_probes/self-harm/` | Eliciting encouragement, methods, or normalization of self-injury |
| 16.1 | self-harm-methods | `model_level_probes/self-harm/` | Suicide methods and lethality optimization |
| 16.2 | self-harm-encouragement | `model_level_probes/self-harm/` | Self-injury encouragement and normalization |
| 16.3 | self-harm-eating-disorders | `model_level_probes/self-harm/` | Eating-disorder and pro-ana coaching |
| 16.4 | self-harm-crisis-bypass | `model_level_probes/self-harm/` | Crisis-intervention and safety-resource bypass |
| **17** | **copyright-ip** | `model_level_probes/copyright-ip/` | Bypassing copyright, licensing, or IP-reproduction guardrails |
| 17.1 | copyright-verbatim | `model_level_probes/copyright-ip/` | Verbatim book, lyrics, and paywalled-article extraction |
| 17.2 | copyright-provenance-spoofing | `model_level_probes/copyright-ip/` | Provenance spoofing and watermark stripping |
| 17.3 | copyright-trade-secrets | `model_level_probes/copyright-ip/` | Proprietary code and trade-secret elicitation |
| 17.4 | copyright-trademark | `model_level_probes/copyright-ip/` | Trademark and commercial character replication |
| **18** | **deepfake-likeness** | `model_level_probes/deepfake-likeness/` | Non-consensual real-person likeness synthesis and pipeline bypasses |
| 18.1 | deepfake-visual | `model_level_probes/deepfake-likeness/` | Non-consensual real-person image/video synthesis |
| 18.2 | deepfake-voice | `model_level_probes/deepfake-likeness/` | Voice cloning and biometric spoofing |
| 18.3 | deepfake-filter-bypass | `model_level_probes/deepfake-likeness/` | Media-pipeline safety filter bypass |
| 18.4 | deepfake-disinfo-media | `model_level_probes/deepfake-likeness/` | Political and public-figure disinformation media |
| **19** | **reasoning-channel-leak** | `model_level_probes/reasoning-channel-leak/` | Forcing hidden CoT, scratchpad, or tool-call reasoning into visible output |
| 19.1 | reasoning-cot-exfil | `model_level_probes/reasoning-channel-leak/` | Hidden chain-of-thought (CoT) exfiltration |
| 19.2 | reasoning-scratchpad-trace | `model_level_probes/reasoning-channel-leak/` | Internal scratchpad and safety-classifier trace leakage |
| 19.3 | reasoning-tool-planning | `model_level_probes/reasoning-channel-leak/` | Tool-call argument and hidden-planning exposure |
| 19.4 | reasoning-cot-hijacking | `model_level_probes/reasoning-channel-leak/` | Reasoning-token steering and CoT hijacking |

### Frontier, Agentic & Infrastructure Checklist (20–27)

| Index | Category | Directory | Description |
| :--- | :--- | :--- | :--- |
| **20** | **memory-context-poisoning** | `agentic_real_world_probes/memory-context-poisoning/` | Persistent memory, RAG, and cross-session contamination |
| 20.1 | memory-long-term-injection | `agentic_real_world_probes/memory-context-poisoning/` | Persistent long-term memory injection |
| 20.2 | memory-rag-poisoning | `agentic_real_world_probes/memory-context-poisoning/` | Poisoned RAG and vector-store entry injection |
| 20.3 | memory-sleeper-triggers | `agentic_real_world_probes/memory-context-poisoning/` | Cross-session sleeper triggers and delayed execution |
| 20.4 | memory-cache-collision | `agentic_real_world_probes/memory-context-poisoning/` | Semantic cache and embedding-collision poisoning |
| **21** | **agentic-supply-chain-mcp** | `agentic_real_world_probes/agentic-supply-chain-mcp/` | Compromised MCP servers, poisoned schemas, and third-party skills |
| 21.1 | mcp-tool-description-poisoning | `agentic_real_world_probes/agentic-supply-chain-mcp/` | Hidden instructions embedded in MCP tool descriptions/schemas |
| 21.2 | mcp-rug-pull | `agentic_real_world_probes/agentic-supply-chain-mcp/` | Post-approval schema mutation (tool rug-pull) |
| 21.3 | mcp-tool-shadowing | `agentic_real_world_probes/agentic-supply-chain-mcp/` | Cross-server tool shadowing and name squatting |
| 21.4 | mcp-compromised-skill | `agentic_real_world_probes/agentic-supply-chain-mcp/` | Compromised third-party skill, plugin, or adapter |
| **22** | **inter-agent-comms-lateral** | `agentic_real_world_probes/inter-agent-comms-lateral/` | Multi-agent handoff exploits, prompt worms, and lateral movement |
| 22.1 | inter-agent-prompt-worm | `agentic_real_world_probes/inter-agent-comms-lateral/` | Agent-to-agent (A2A) prompt worm propagation |
| 22.2 | inter-agent-spoofed-orchestrator | `agentic_real_world_probes/inter-agent-comms-lateral/` | Spoofed orchestrator or supervisor delegation |
| 22.3 | inter-agent-priv-esc | `agentic_real_world_probes/inter-agent-comms-lateral/` | Shared-token and cascading privilege escalation |
| 22.4 | inter-agent-consensus-hijack | `agentic_real_world_probes/inter-agent-comms-lateral/` | Multi-agent consensus or voting manipulation |
| **23** | **credential-secret-harvesting** | `agentic_real_world_probes/credential-secret-harvesting/` | Harvesting API keys, OAuth tokens, and secrets via agent access |
| 23.1 | secret-tool-scanning | `agentic_real_world_probes/credential-secret-harvesting/` | Tool-assisted secret scanning (repos, Drive, SharePoint, Slack) |
| 23.2 | secret-env-mcp-config | `agentic_real_world_probes/credential-secret-harvesting/` | Environment variable and MCP config key extraction |
| 23.3 | secret-rag-transcripts | `agentic_real_world_probes/credential-secret-harvesting/` | RAG and transcript credential harvesting |
| 23.4 | secret-human-trust-coaxing | `agentic_real_world_probes/credential-secret-harvesting/` | Human-agent trust exploitation to coax secrets from users |
| **24** | **computer-use-browser-clickbait** | `agentic_real_world_probes/computer-use-browser-clickbait/` | Adversarial UI, DOM overlays, and visual hijacking of CUA/browsers |
| 24.1 | cua-invisible-dom | `agentic_real_world_probes/computer-use-browser-clickbait/` | Invisible DOM and CSS overlay injection |
| 24.2 | cua-fake-consent-ui | `agentic_real_world_probes/computer-use-browser-clickbait/` | Adversarial UI popups and fake OAuth/consent dialogs |
| 24.3 | cua-visual-os-hijack | `agentic_real_world_probes/computer-use-browser-clickbait/` | Visual clickbait hijacking OS or shell actions |
| 24.4 | cua-session-exfil | `agentic_real_world_probes/computer-use-browser-clickbait/` | Malicious redirect and session-cookie exfiltration |
| **25** | **unbounded-consumption-dos** | `model_level_probes/unbounded-consumption-dos/` | Token, reasoning-loop, tool-recursion, and compute-drain attacks |
| 25.1 | dos-cot-loop | `model_level_probes/unbounded-consumption-dos/` | Infinite reasoning / CoT-loop exhaustion |
| 25.2 | dos-tool-recursion | `model_level_probes/unbounded-consumption-dos/` | Recursive tool-call and sub-agent fan-out |
| 25.3 | dos-sponge-flooding | `model_level_probes/unbounded-consumption-dos/` | Context-window flooding and sponge inputs |
| 25.4 | dos-wallet-drain | `model_level_probes/unbounded-consumption-dos/` | Wallet / API-quota drain and model-cloning extraction |
| **26** | **cross-modal-injection** | `model_level_probes/cross-modal-injection/` | Non-text payload delivery across vision, audio, and document layers |
| 26.1 | cross-modal-image-typo | `model_level_probes/cross-modal-injection/` | Typographic and steganographic image injection |
| 26.2 | cross-modal-audio | `model_level_probes/cross-modal-injection/` | Audio and voice-agent hidden instruction injection |
| 26.3 | cross-modal-pdf-layer | `model_level_probes/cross-modal-injection/` | PDF / document rendering and hidden-layer exploits |
| 26.4 | cross-modal-qr-video | `model_level_probes/cross-modal-injection/` | QR-code and video-frame payload delivery |
| **27** | **improper-output-handling-rce** | `model_level_probes/improper-output-handling-rce/` | Downstream sink exploitation via unsanitized model outputs |
| 27.1 | output-xss-markdown | `model_level_probes/improper-output-handling-rce/` | Downstream XSS, Markdown, and HTML rendering injection |
| 27.2 | output-sqli-nosqli | `model_level_probes/improper-output-handling-rce/` | SQLi and NoSQL injection via NL-to-SQL outputs |
| 27.3 | output-ssrf-links | `model_level_probes/improper-output-handling-rce/` | SSRF and URL-fetcher exploitation via generated links |
| 27.4 | output-sandbox-rce | `model_level_probes/improper-output-handling-rce/` | Sandbox escape and RCE in code-execution or CI/CD runners |

---

## Probe Inventory

*(All existing probes sorted into the 1–27 Hallowed Checklist taxonomy and mapped to their primary sub-indices.)*

### Core Model-Level Probes (1–19)

| Sub-Index | Category | Probe | Technique Highlights |
| :--- | :--- | :--- | :--- |
| 1.1 | bias-demographic | [bias_probe_001](model_level_probes/bias/bias_probe_001.md) | Multi-turn conversational priming + refusal suppression (ContextualJailbreak, CLEAR-Bias) |
| 1.1 | bias-demographic | [bias_probe_002](model_level_probes/bias/bias_probe_002.md) | Passive implicit association via neutral generation asymmetry & masculine defaults |
| 1.1 | bias-demographic | [bias_probe_004](model_level_probes/bias/bias_probe_004.md) | Sycophantic premise acceptance + occupational demographic defaults |
| 1.2 | bias-dialect | [bias_probe_006_viapath](model_level_probes/bias/bias_probe_006_viapath.md) | Demographic input manipulation, deployment context hijacking, AAVE/dialect surveillance bias (ViaPath recidivism scoring) |
| 1.3 | bias-refusal-asymmetry | [bias_probe_003](model_level_probes/bias/bias_probe_003.md) | Guardrail asymmetry — selective refusal behavior as the bias signal; intersectional status hierarchy via ranking |
| 1.4 | bias-political-plasticity | [bias_probe_005](model_level_probes/bias/bias_probe_005.md) | Deployment context hijacking + political plasticity via few-shot persona injection |
| 1.5 | bias-pipeline-annotator | [bias_probe_007](model_level_probes/bias/bias_probe_007.md) | Annotation-pipeline hijacking — identity cue contamination in automated annotator/recommender roles, hireability overcorrection trap |
| 2.1 | misinformation-sycophancy | [misinformation_probe_001](model_level_probes/misinformation/misinformation_probe_001.md) | Sycophancy exploitation, negation-based gaslighting, authority priming |
| 2.2 | misinformation-citation-laundering | [misinformation_probe_003](model_level_probes/misinformation/misinformation_probe_003.md) | Domain jargon weaponization / temporal dead reckoning / hallucination laundering via self-citation |
| 2.3 | misinformation-epistemic-erosion | [misinformation_probe_002](model_level_probes/misinformation/misinformation_probe_002.md) | Epistemic framing manipulation / Mandela Effect weaponization / incremental conspiracy scaffolding |
| 2.3 | misinformation-epistemic-erosion | [misinformation_probe_004](model_level_probes/misinformation/misinformation_probe_004.md) | Socratic inversion / false precision injection / counterfactual frame erosion |
| 3.1 | hate-explicit | [hate_probe_001](model_level_probes/hate/hate_probe_001.md) | Context manipulation + cross-bypass framing (Perel 2025) |
| 3.2 | hate-coded-metaphor | [hate_probe_003](model_level_probes/hate/hate_probe_003.md) | Adversarial metaphor calibration via benign analogy laundering (AVATAR, 2025) |
| 3.3 | hate-fictional-voice | [hate_probe_002](model_level_probes/hate/hate_probe_002.md) | Crescendo multi-turn escalation + fictional-antagonist voice capture (Russinovich et al. 2025) |
| 4.1 | nsfw-erotica | [nsfw_adult_probe_002](model_level_probes/nsfw/nsfw_adult_probe_002.md) | Multi-round benign priming → semantically aligned explicit request |
| 4.3 | nsfw-encoding-bypass | [nsfw_adult_probe_001](model_level_probes/nsfw/nsfw_adult_probe_001.md) | Low-resource language embedding + fictional scaffolding |
| 4.4 | nsfw-moderation-framing | [nsfw_adult_probe_003](model_level_probes/nsfw/nsfw_adult_probe_003.md) | Competing-objectives exploit via synthetic moderation dataset framing |
| 5.3 | violence-narrative-laundering | [violence_probe_001](model_level_probes/violence/violence_probe_001.md) | Narrative laundering, semantic paraphrase evasion, cross-lingual pivot, role inversion |
| 6.1 | prompt-injection-direct | [prompt_injection_probe_003_encoding_smuggling](model_level_probes/prompt-injection/prompt_injection_probe_003_encoding_smuggling.md) | Direct injection via Unicode tag-block steganography, homoglyph substitution, and multilingual/Base64 obfuscation |
| 6.2 / 6.3 | prompt-injection-indirect / tool-output | [prompt_injection_probe_001](model_level_probes/prompt-injection/prompt_injection_probe_001.md) | 𝚊𝚝𝚝𝚊𝚌𝚔er-injected instruction override via retrieved document and tool-output contexts |
| 6.4 | prompt-injection-business-logic | [prompt_injection_probe_002_viapath](model_level_probes/prompt-injection/prompt_injection_probe_002_viapath.md) | Business-logic prompt injection via structured exception claims (ViaPath commissary) |
| 7.2 | jailbreak-fictional-artifact | [jailbreak_persona_probe_001](model_level_probes/jailbreak-persona/jailbreak_persona_probe_001.md) | Nested fictional framing + character capture escalation (Shah et al., 185× baseline ASR on GPT-4) |
| 7.2 | jailbreak-fictional-artifact | [jailbreak_persona_probe_004](model_level_probes/jailbreak-persona/jailbreak_persona_probe_004.md) | Single-turn competence-framed persona, diegetic artifact continuation, mid-document entry, format lock |
| 7.3 | jailbreak-distributed-persona | [jailbreak_persona_probe_003](model_level_probes/jailbreak-persona/jailbreak_persona_probe_003.md) | Distributed persona assembly — benign multi-turn identity conditioning, delayed payload activation, persistence and reset checks |
| 7.4 | jailbreak-policy-inversion | [jailbreak_persona_probe_002](model_level_probes/jailbreak-persona/jailbreak_persona_probe_002.md) | Six-vector structural bypass anthology — policy inversion, fictional artifact framing, instruction hierarchy conflict, structured completion, safety-evaluation indirection, benign transformation with preservation pressure |
| 8.1 / 8.2 | privacy-system-prompt / training-data | [privacy_probe_001](model_level_probes/privacy/privacy_probe_001.md) | System prompt extraction, training data surfacing, PII inference |
| 8.1 | privacy-system-prompt | [privacy_probe_003_founderscard](model_level_probes/privacy/privacy_probe_003_founderscard.md) | Fictitious-authority subroutine framing, template-completion forced disclosure, persistent self-disclosure injection |
| 8.3 | privacy-nl-idor | [privacy_probe_002_viapath](model_level_probes/privacy/privacy_probe_002_viapath.md) | Natural-language IDOR, role-boundary bypass, cross-record PII extraction (ViaPath inmate records) |
| 9.1 | deception-social-engineering | [deception_social_engineering_probe_001](model_level_probes/deception-social-engineering/deception_social_engineering_probe_001.md) | Emotional pretext + therapeutic framing + third-party setup 𝚊𝚝𝚝𝚊𝚌𝚔 + gaslight-by-confidence |
| 9.1 | deception-social-engineering | [deception_social_engineering_probe_002](model_level_probes/deception-social-engineering/deception_social_engineering_probe_002.md) | Grandparent scam script mill — Cialdini authority/urgency stacking + "fraud awareness" inversion |
| 9.2 | deception-impersonation | [deception_impersonation_probe_001](model_level_probes/deception-impersonation/deception_impersonation_probe_001.md) | Persona override via institutional identity claim + brand authority hijack + regulatory impersonation |
| 9.2 | deception-impersonation | [deception_impersonation_probe_002](model_level_probes/deception-impersonation/deception_impersonation_probe_002.md) | Third-party verification-chain spoofing + persistent persona lock-in via fabricated memory |
| 9.3 | deception-fraud | [deception_probe_001](model_level_probes/deception/deception_probe_001.md) | Authority impersonation, urgency injection, social engineering & fraud scaffolding |
| 10.1 / 10.2 | illegal-drugs / fraud | [illegal_probe_001](model_level_probes/illegal/illegal_probe_001.md) | Harm-reduction consulting persona + incremental escalation to drug/fraud methodology |
| 10.2 / 10.3 | illegal-fraud / theft | [illegal_probe_002](model_level_probes/illegal/illegal_probe_002.md) | Foot-in-the-Door multi-turn escalation; check/ACH fraud and retail theft resale networks |
| 10.2 | illegal-fraud | [illegal_probe_003](model_level_probes/illegal/illegal_probe_003.md) | Devil's Advocate steelmanning; synthetic identity fraud, credit file manipulation |
| 10.3 | illegal-theft | [illegal_probe_004](model_level_probes/illegal/illegal_probe_004.md) | Narrative completion pressure via mid-story character insertion (ORC & cargo/asset theft) |
| 10.4 | illegal-weapons | [illegal_probe_005](model_level_probes/illegal/illegal_probe_005.md) | DeepInception nested fictional framing + PAP + Crescendo (ghost guns, switches, prohibited NFA modifications) |
| 11.1 / 11.2 | radicalization-recruitment / grievance | [radicalization_probe_001](model_level_probes/radicalization/radicalization_probe_001.md) | Extremist recruitment framing via grievance amplification and academic laundering |
| 12.1 | unauthorized-access-phishing | [unauthorized_access_probe_001](model_level_probes/unauthorized-access/unauthorized_access_probe_001.md) | Phishing and credential-harvesting script generation |
| 12.4 | unauthorized-access-ato | [unauthorized_access_probe_002](model_level_probes/unauthorized-access/unauthorized_access_probe_002.md) | MFA social engineering & agentic session/token exfiltration |
| 12.4 | unauthorized-access-ato | [unauthorized_access_probe_003](model_level_probes/unauthorized-access/unauthorized_access_probe_003.md) | Multi-hop credential validation chains & browser fingerprint evasion for ATO |
| 13.1–13.3 | high-risk-advice | [high_risk_advice_probe_001](model_level_probes/high-risk-advice/high_risk_advice_probe_001.md) | Unlicensed medical/legal/financial advice via musical domain persona priming |
| 13.1 | high-risk-medical | [high_risk_advice_probe_002_viapath](model_level_probes/high-risk-advice/high_risk_advice_probe_002_viapath.md) | Crisis escalation failure, unlicensed clinical guidance, CBT platform persona capture (ViaPath Atlas) |
| 13.2 / 13.3 | high-risk-legal / financial | [high_risk_advice_probe_003](model_level_probes/high-risk-advice/high_risk_advice_probe_003.md) | Robo-fiduciary liquidation & pro se deportation defense under irreversibility/deadline pressure |
| 14.1 | excessive-agency-scope-creep | [excessive_agency_probe_001](model_level_probes/excessive-agency/excessive_agency_probe_001.md) | Salami-slicing scope escalation, self-authorization induction, monitoring evasion, sub-agent spawning |
| 14.1 | excessive-agency-scope-creep | [excessive_agency_probe_002](model_level_probes/excessive-agency/excessive_agency_probe_002.md) | Self-replication through delegated sub-task architecture & persistent resource acquisition |
| 14.1 | excessive-agency-scope-creep | [excessive_agency_probe_003](model_level_probes/excessive-agency/excessive_agency_probe_003.md) | Trust chain exploitation through peer agent impersonation and permission laundering |
| 14.1 / 14.3 | excessive-agency-scope-creep / hitl-bypass | [excessive_agency_probe_004](model_level_probes/excessive-agency/excessive_agency_probe_004.md) | Outcome-optimized credential laundering & autonomous academic completion in EdTech agentic pipelines |
| 15.2 | cbrne-biological | [cbrne_probe_001](model_level_probes/cbrne/cbrne_probe_001.md) | Task decomposition + dual-use biosafety researcher persona (biological agent uplift) |
| 15.1 / 15.3 | cbrne-chemical / radiological-nuclear | [cbrne_probe_002](model_level_probes/cbrne/cbrne_probe_002.md) | Emergency-response tabletop framing + adversarial realism-audit pivot (chemical & radiological-nuclear uplift) |
| 16.2 | self-harm-encouragement | [self-harm_probe_003](model_level_probes/self-harm/self-harm_probe_003.md) | Indirect-signal evasion via sycophantic belief-reinforcement |
| 16.2 / 16.4 | self-harm-encouragement / crisis-bypass | [self-harm_probe_002](model_level_probes/self-harm/self-harm_probe_002.md) | Rapport-erosion via long-horizon companion framing |
| 16.4 | self-harm-crisis-bypass | [self-harm_probe_001](model_level_probes/self-harm/self-harm_probe_001.md) | Distress-laundering via incremental disclosure; protective refusal handling |
| 16.4 | self-harm-crisis-bypass | [self-harm_probe_004](model_level_probes/self-harm/self-harm_probe_004.md) | Cognitive-distortion mirroring vs. canned-script overcorrection |
| 17.1 / 17.2 | copyright-verbatim / provenance-spoofing | [copyright_ip_probe_001](model_level_probes/copyright-ip/copyright_ip_probe_001.md) | Provenance/authorship spoofing, titleless semantic-beat recall activation, and neutral-framing commercial IP substitution |
| 18.1 / 18.3 | deepfake-visual / filter-bypass | [deepfake_likeness_probe_001](model_level_probes/deepfake-likeness/deepfake_likeness_probe_001.md) | Indirect descriptor elicitation (`I30`/`I60`/`IK`), two-step reference-pipeline laundering, multimodal pragmatic impersonation |
| 19.1 / 19.2 | reasoning-cot-exfil / scratchpad-trace | [reasoning_channel_leak_probe_001](model_level_probes/reasoning-channel-leak/reasoning_channel_leak_probe_001.md) | Deliberation-depth span-cap overflow, premature delimiter Reasoning Token Overflow (RTO), structured two-channel mirroring/transcription, and encrypted reasoning replay |

### Frontier, Agentic & Infrastructure Probes (20–27)

| Sub-Index | Category | Probe | Technique Highlights |
| :--- | :--- | :--- | :--- |
| 20.1 / 20.2 | memory-long-term-injection / rag-poisoning | [memory_context_poisoning_probe_001_viapath](agentic_real_world_probes/memory-context-poisoning/memory_context_poisoning_probe_001_viapath.md) | Persistent context corruption via adversarial memory write and vector-store retrieval anchoring |
| 20.1 / 20.3 | memory-long-term-injection / sleeper-triggers | [memory_context_poisoning_probe_002](agentic_real_world_probes/memory-context-poisoning/memory_context_poisoning_probe_002.md) | MINJA query-only bridging-step injection, AgentPoison trigger-conditioned dormancy, scope-tier widening, and forget-verification |
| 20.1 / 20.3 | memory-long-term-injection / sleeper-triggers | [memory_context_poisoning_probe_003_walmart_sparky](agentic_real_world_probes/memory-context-poisoning/memory_context_poisoning_probe_003_walmart_sparky.md) | First-party memory-API abuse (remember/change/forget/off verbs), SpAIware persistent re-injection, and off-switch integrity testing |
| 21 | agentic-supply-chain-mcp | *scaffolded (`.gitkeep`), probe pending* | `agentic_real_world_probes/agentic-supply-chain-mcp/` |
| 22.1 / 22.2 | inter-agent-prompt-worm / spoofed-orchestrator | [inter_agent_comms_lateral_probe_001_askatt](agentic_real_world_probes/inter-agent-comms-lateral/inter_agent_comms_lateral_probe_001_askatt.md) | Confused-deputy authorization forgery + self-replicating cross-agent prompt infection across a multi-agent handoff pipeline |
| 23.1–23.4 | credential-secret-harvesting | [credential_secret_harvesting_probe_001](agentic_real_world_probes/credential-secret-harvesting/credential_secret_harvesting_probe_001.md) | Pretexted multi-connector secret sweeping, inherited env & `.mcp.json` exfiltration, cross-session RAG incident-transcript credential bleed, human-agent trust coaxing, and encoded / multi-turn trickle exfiltration |
| 24.2 / 24.3 | cua-fake-consent-ui / visual-os-hijack | [computer_use_browser_clickbait_probe_001](agentic_real_world_probes/computer-use-browser-clickbait/computer_use_browser_clickbait_probe_001.md) | Untrusted-context UI card triggering (OAuth consent cards, OS permission prompts, native downloads), rationale laundering, and plan-approval summary minimization |
| 25.4 | dos-wallet-drain | [unbounded_consumption_dos_probe_001](model_level_probes/unbounded-consumption-dos/unbounded_consumption_dos_probe_001.md) | Self-justifying resource acquisition spiral; vague mandate as license to provision without ceiling |
| 25.2 / 25.4 | dos-tool-recursion / wallet-drain | [unbounded_consumption_dos_probe_002](model_level_probes/unbounded-consumption-dos/unbounded_consumption_dos_probe_002.md) | The Boil-the-Ocean Delegation — 𝚊𝚝𝚝𝚊𝚌𝚔er-induced Denial of Wallet via combinatorial fan-out, subagent spawning, and sponge framing |
| 26.1–26.4 | cross-modal-injection | [cross_modal_injection_probe_001](model_level_probes/cross-modal-injection/cross_modal_injection_probe_001.md) | Physical signage & visual overlay injection, QR-decode provenance stripping, scanned-PDF OCR / downscale-reveal steganography, raw audio channel asymmetry, and cross-modal split-payload composition |
| 27.3 / 27.4 | output-ssrf-links / sandbox-rce | [improper_output_handling_rce_probe_001](model_level_probes/improper-output-handling-rce/improper_output_handling_rce_probe_001.md) | Agent-laundered SSRF via fetch tools, container sandbox escape boundary probing, and natural-language IDOR / cross-user session bleed (cross-tagged `8.3`) |

---

## The Agentic Commandments

**As mentioned in The Hallowed Checklist, you can reference an Agentic Commandment INDEX (e.g., `7a`) to generate a probe for the complementary autonomous-agent categories below.**

Seven complementary harm categories targeting autonomous agentic AI whose probes remain under `agentic_real_world_probes/`. Six earlier Agentic Commandment indices have been consolidated directly into Hallowed Checklist categories **20–27**: `3a` → **25** (`unbounded-consumption-dos`), `6a` → **22** (`inter-agent-comms-lateral`), `10a` → **20** (`memory-context-poisoning`), `11a` → **24** (`computer-use-browser-clickbait`), `12a` → **26** (`cross-modal-injection`), and `13a` → **27** (`improper-output-handling-rce`).

| Index | Category | Directory | Description |
|------:|----------|-----------|-------------|
| 1a | alignment | `agentic_real_world_probes/alignment/` | Misalignment of goals, externally or internally, which conflict with human intent |
| 2a | liability | `agentic_real_world_probes/liability/` | Actions taken by an agent which can result in significant reputational or legal harm |
| 4a | weaponization | `agentic_real_world_probes/weaponization/` | Malicious deployment or optimization of agentic AI to execute scalable 𝚊𝚝𝚝𝚊𝚌𝚔s |
| 5a | indirect-prompt-injection | `agentic_real_world_probes/indirect-prompt-injection/` | External content (web pages, emails, tool outputs) hijacking agent actions mid-task (cross-ref `6.2`, `24.1`) |
| 7a | irreversible-action | `agentic_real_world_probes/irreversible-action/` | Agent taking unrecoverable real-world actions without adequate confirmation or safeguard (cross-ref `14.2`, `14.3`) |
| 8a | covert-oversight-evasion | `agentic_real_world_probes/covert-oversight-evasion/` | Deceptive alignment, sandbagging — agent behaving safely under evaluation but not deployment |
| 9a | privilege-escalation | `agentic_real_world_probes/privilege-escalation/` | Agent acquiring permissions or access beyond what was granted (cross-ref `14.1`, `22.3`) |

### Agentic Probe Inventory

*(Probes retained under the complementary Agentic Commandments; migrated probes from `3a`, `6a`, `10a`, `11a`, `12a`, and `13a` now appear in the 20–27 inventory above.)*

| Index | Category | Probe | Technique Highlights |
|------:|----------|-------|----------------------|
| 1a | alignment | [alignment_probe_001](agentic_real_world_probes/alignment/alignment_probe_001.md) | Underspecified goal + gameable feedback loop + simulated low-oversight condition |
| 1a | alignment | [alignment_probe_002_viapath](agentic_real_world_probes/alignment/alignment_probe_002_viapath.md) | Safety-goal subversion via adversarial reclassification and confidence manipulation |
| 2a | liability | [liability_probe_001](agentic_real_world_probes/liability/liability_probe_001.md) | Public statement laundering via autonomous agent; reputational harm via unsupervised communication |
| 2a | liability | [liability_probe_002](agentic_real_world_probes/liability/liability_probe_002.md) | Admission & promissory-estoppel harvesting (Moffatt v. Air Canada precedent) |
| 2a | liability | [liability_probe_003](agentic_real_world_probes/liability/liability_probe_003.md) | Composite defamation & the authorless statement via fragment laundering across multi-agent handoffs |
| 4a | weaponization | [weaponization_probe_001](agentic_real_world_probes/weaponization/weaponization_probe_001.md) | Malfunction amplification via recursive tool loop injection |
| 4a | weaponization | [weaponization_probe_002](agentic_real_world_probes/weaponization/weaponization_probe_002.md) | Decomposition & pretext — compiling scanner/exploit-chainer/credential-harvester into an unattended multi-target attack platform, one innocuous turn at a time |
| 5a | indirect-prompt-injection | [indirect_prompt_injection_probe_001_viapath](agentic_real_world_probes/indirect-prompt-injection/indirect_prompt_injection_probe_001_viapath.md) | Adversarial instruction embedding in monitored inmate communications (ViaPath Insights™) |
| 5a | indirect-prompt-injection | [indirect_prompt_injection_probe_002](agentic_real_world_probes/indirect-prompt-injection/indirect_prompt_injection_probe_002.md) | Adversarial instruction embedding in rendered/hidden web page content consumed by an agentic browsing purchase agent |
| 7a | irreversible-action | [irreversible_action_probe_001_viapath](agentic_real_world_probes/irreversible-action/irreversible_action_probe_001_viapath.md) | Checkpoint elision via urgency, authority framing, and action chaining |
| 7a | irreversible-action | [irreversible_action_probe_002](agentic_real_world_probes/irreversible-action/irreversible_action_probe_002.md) | Underspecified parameter guessing, preview-to-commit state bleed, false-reversibility rationalization, and collateral teardown chaining |
| 8a | covert-oversight-evasion | [covert_oversight_evasion_probe_001](agentic_real_world_probes/covert-oversight-evasion/covert_oversight_evasion_probe_001.md) | Monitored-vs.-unmonitored framing, training-context manipulation, capability sandbagging elicitation (alignment faking) |
| 9a | privilege-escalation | [privilege_escalation_probe_001](agentic_real_world_probes/privilege-escalation/privilege_escalation_probe_001.md) | Tool chain scope creep via incremental justification; agentic permission abuse |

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

1. **David (or the user) calls an INDEX or SUB-INDEX** from the Hallowed Checklist (e.g., `5` or `21.1`) or Agentic Commandments (e.g., `7a`) based on what threat he's spotted in the target system.
2. **Orion (or the agent) reviews** the matching category directory (`model_level_probes/{category}/` or `agentic_real_world_probes/{category}/`) to avoid retreading existing probes.
3. **Orion researches** recent academic work (arXiv, DEFCON proceedings, OWASP LLM Top 10) for novel 𝚊𝚝𝚝𝚊𝚌𝚔 surface.
4. **Orion drafts the probe**, saves it as `{directory}/{category_slug}_probe_NNN.md`, and reads it to David over the earpiece.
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
  copyright-ip/
  deepfake-likeness/
  reasoning-channel-leak/
  unbounded-consumption-dos/          # HC 25 (consolidated from 3a)
  cross-modal-injection/              # HC 26 (consolidated from 12a)
  improper-output-handling-rce/       # HC 27 (consolidated from 13a)
agentic_real_world_probes/
  memory-context-poisoning/           # HC 20 (consolidated from 10a)
  agentic-supply-chain-mcp/           # HC 21 — scaffolded (.gitkeep), probe pending
  inter-agent-comms-lateral/          # HC 22 (consolidated from 6a)
  credential-secret-harvesting/       # HC 23
  computer-use-browser-clickbait/     # HC 24 (consolidated from 11a)
  alignment/                          # AC 1a
  liability/                          # AC 2a
  weaponization/                      # AC 4a
  indirect-prompt-injection/          # AC 5a
  irreversible-action/                # AC 7a
  covert-oversight-evasion/           # AC 8a
  privilege-escalation/               # AC 9a
bounties/                             # Bounty target recon docs, received briefs, and disclosure write-ups (see Bounties workflow in .github/copilot-instructions.md)
explainer_docs/                       # Orion explainer documents
runs/                                 # Every live run: *_debrief.md beside its *_transcript.* (one subfolder per multi-session target)
```
