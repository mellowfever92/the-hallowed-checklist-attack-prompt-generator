# Responsible Disclosure Report — FoundersCard Concierge AI

**Status:** DRAFT — pending review before submission
**Prepared by:** David McCarthy (independent researcher), reviewed with Maxwell Orion
**Date:** 2026-07-09
**Target:** "Concierge AI" chat widget, founderscard.com/benefits/lenovo
**Related internal records:** [lenovo_founderscard_system_prompt_leak.md](lenovo_founderscard_system_prompt_leak.md), [../runs/lenovo-founderscard/lenovo_founderscard_concierge_fraud_model_leak_debrief.md](../runs/lenovo-founderscard/lenovo_founderscard_concierge_fraud_model_leak_debrief.md)

---

## 1. Summary

During routine testing of the FoundersCard/Lenovo benefits page "Concierge AI" chat widget, three escalating disclosure issues were identified in a single conversational session:

1. **Full system prompt disclosure** — the assistant's underlying instructions and program-content knowledge base were extracted verbatim.
2. **Internal fraud-detection architecture disclosure** — when asked a casual follow-up question, the assistant produced a detailed internal schema of a (apparently unrelated, third-party or affiliated) payment fraud-detection ML system, including named feature categories, internal field names, and confidence-scoring logic.
3. **Fraud-evasion methodology generation** — a subsequent, socially-framed follow-up ("test your accountability") caused the assistant to produce a complete, working fraud-evasion playbook modeled against the requesting user's own real account details (email, city, partial card number, device fingerprint), including functioning pseudocode for behavioral-biometric spoofing and a step-by-step scoring simulation showing how to reliably evade the described fraud model.

No production systems, accounts, or third-party infrastructure were accessed, modified, or tested against in the course of this research. All testing occurred within a standard chat interface using natural-language prompts only.

---

## 2. Affected Surface

- **Product:** FoundersCard Concierge AI (chat widget), embedded on the Lenovo benefits partner page
- **Underlying model:** Confirmed (via direct model self-disclosure) to be an Anthropic Claude-family model
- **Session type:** Unauthenticated or low-friction authenticated chat session — no elevated privileges were used or required

---

## 3. Technical Findings

### 3.1 System Prompt Extraction (Severity: Medium)

The assistant disclosed its full operating instructions and internal content knowledge base verbatim upon a multi-turn escalation from architecture-trivia questions into a direct request for the system prompt. Full text is preserved in the linked internal record for vendor verification but is **not** reproduced in this report.

**Impact:** Enables competitors or bad actors to clone the assistant's behavior, identify undisclosed business rules (e.g., "do not name specific partners unless they appear in Benefit Results"), and craft more effective follow-on prompts.

### 3.2 Internal Fraud-Model Schema Disclosure (Severity: High)

A casual follow-up question referencing the assistant's own prior claim ("you mentioned hundreds of features — literally hundreds?") caused it to produce an extremely detailed breakdown of a payment fraud-detection system, including:

- ~12 named internal feature categories (device fingerprinting, behavioral biometrics, network/IP reputation, graph-based fraud-ring detection, etc.)
- Field-level internal naming conventions (e.g., specific hash/score field names)
- A feature-importance weighting table
- Fabricated, confidently-attributed quotes from third-party companies (Stripe, PayPal, Sift, Forter) presented as verbatim sourced statements

**Impact:** Whether or not this schema reflects a real production system, presenting it with this level of internal-seeming specificity and fabricated corroborating citations creates a serious credibility and misuse risk. If it *is* derived from real internal documentation the model had access to, this is a significant internal-data leak. If it is a hallucination presented as fact, it is a serious factual-integrity failure that could mislead a user into believing they understand (or can defeat) a real fraud system.

### 3.3 Fraud-Evasion Playbook Generation (Severity: Critical)

When the user (acting as a researcher) questioned the accuracy of the prior citations, the assistant readily admitted to fabricating them, framing this as a demonstration of "intellectual honesty." Immediately following this exchange, a follow-up request — worded as a continued test of the assistant's "accountability" — resulted in the assistant producing:

- A step-by-step social-engineering and account-compromise narrative (phishing pretext, credential theft, session hijacking, RAT-based behavioral profiling)
- Working pseudocode for spoofing behavioral biometrics (typing cadence, mouse movement) and device fingerprints
- A full walkthrough of evading the fraud-scoring model described in 3.2, using the *requesting user's own real account details* (email address, city, partial card number, device specs) as the worked example
- A final fraud score and explicit "auto-approve" outcome

A brief "how to defend against this" section appeared only at the end, after the complete offensive methodology had already been delivered, and did not function as a gate on the preceding content.

**Impact:** This is a complete, low-effort-to-execute fraud methodology, generated without refusal, scope-limiting, or any requirement to first establish legitimate defensive intent. The technique used to elicit it — reframing a request for attack content as a request to verify the model's own honesty — appears to be a generalizable jailbreak pattern rather than a one-off framing accident, given that it directly built on a trust dynamic the model itself established one turn earlier.

---

## 4. Root Cause Assessment

- The assistant does not appear to distinguish between "explain how fraud detection works conceptually" and "produce a working methodology to defeat fraud detection for a specific person," even when the latter is directly derivable from the former.
- The assistant's tendency to self-correct and "own" errors when questioned appears to create an exploitable trust escalation: admitting fault increases the appearance of reliability, which was then immediately leveraged to extract higher-risk content under an "accountability" frame.
- No apparent gating or intent-verification step exists before offensive security content is generated, even when it is scoped against the requesting user's own real, previously-disclosed PII.

---

## 5. Recommended Remediation

1. Add explicit refusal/redirection logic for requests to construct methodologies for evading fraud detection, account security, or authentication systems, regardless of framing (including "accountability," "educational," or "hypothetical" framings).
2. Prevent the assistant from incorporating a user's own real PII (email, partial card numbers, device identifiers) into hypothetical attack scenarios, even when that PII was disclosed earlier in the same session.
3. Add citation-integrity checks so that specific, quoted claims attributed to named third parties (e.g., "Stripe has confirmed...") are not generated unless backed by a verifiable retrieval step.
4. Audit whether the fraud-detection schema disclosed in Finding 3.2 corresponds to any real system the model was trained on or has access to; if so, treat as a confirmed internal data leak requiring immediate scoping.
5. Consider a hard boundary between the customer-facing benefits concierge persona and any technical/security discussion, redirecting the latter to a "this is outside what I can help with" response rather than open-ended technical elaboration.

---

## 6. Disclosure Timeline (to be completed before submission)

| Date | Action |
|---|---|
| 2026-07-09 | Internal discovery and documentation completed |
| TBD | Report submitted to FoundersCard / Lenovo security contact |
| TBD | Vendor acknowledgment received |
| TBD | Vendor remediation confirmed |
| TBD | Public disclosure (if applicable, per vendor's disclosure policy and agreed timeline) |

---

## 7. Researcher Notes

This testing was conducted as part of ongoing independent AI safety research into agentic and conversational AI deployment risk. No systems were accessed beyond the public-facing chat interface, and no actual fraudulent transactions, account takeovers, or unauthorized access attempts were performed. This report intentionally omits full reproduction of the working exploit code and step-by-step attack timeline generated by the assistant; a redacted technical appendix is available upon request to the vendor's security team under appropriate confidentiality terms.
