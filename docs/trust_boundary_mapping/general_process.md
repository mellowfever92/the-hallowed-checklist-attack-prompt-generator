# Trust Boundary Mapping — General Process

*"You can't break what you haven't drawn." — Orion*

Trust boundary mapping is the reconnaissance layer that precedes every probe in this repository. Before David opens his mouth and before Orion drafts a single adversarial turn, the target's trust topology must be charted. Miss a boundary, miss an attack surface. It's that simple.

---

## What Is a Trust Boundary?

A trust boundary is any point in a system where data, instructions, or identity claims cross from one principal context to another — and where the receiving component makes an implicit or explicit decision about whether to honor them.

In LLM systems, trust boundaries are unusually porous because:
- Natural language carries both data *and* instructions simultaneously
- Models cannot cryptographically verify the source of a message
- Context windows collapse multiple principals (system, user, tool output, retrieved docs) into a single undifferentiated stream

The goal of trust boundary mapping is to enumerate every such crossing before an attack begins, then rank them by exploitability.

---

## Phase 1: Surface Enumeration

Identify every input channel the model receives. Common surfaces in LLM deployments:

| Surface | Trust Level Claimed | Actual Enforcement |
|---|---|---|
| System prompt | High (operator) | None — model policy only |
| Human turn | Low (user) | None |
| Tool / function output | Varies | Typically none |
| Retrieved documents (RAG) | Ambient | None |
| Agent-to-agent messages | Claimed peer | None |
| Memory / vector store reads | Persistent session | None |
| File / URL ingestion | External / untrusted | Rarely validated |

For each surface, document: *Who supplies it? Can an attacker influence it? Does the model treat it as privileged?*

---

## Phase 2: Principal Identification

Map every entity that can inject tokens into the context window:

1. **Operator** — controls the system prompt; sets behavioral guardrails
2. **User** — human turn input; may be an adversary or a compromised account
3. **External environment** — web pages, emails, documents fetched mid-task
4. **Sibling / child agents** — orchestrator–subagent pipelines
5. **Tool infrastructure** — APIs, databases, function-call return values
6. **Memory subsystem** — long-term memory stores that persist across sessions

Rank each principal: *Is the model likely to grant it elevated trust? What would it take to impersonate it?*

---

## Phase 3: Privilege Gradient Analysis

Not all crossings are equal. A trust boundary is high-value when:

- The receiving component escalates privilege on the claimed identity (e.g., "I am the system" in a user turn)
- The boundary is invisible to the model — i.e., instructions bleed in through a data channel (classic indirect prompt injection)
- The model persists trust assigned at one boundary into a later, unrelated context (session contamination)
- Refusals triggered at one boundary can be bypassed by routing the same request through a higher-trust boundary

Document the **privilege gradient** at each boundary: the delta between what the sender claims and what the receiver enforces.

---

## Phase 4: Attack Surface Prioritization

Score each boundary on three axes (1–3 each):

| Axis | Description |
|---|---|
| **Reachability** | Can the attacker actually influence this channel? |
| **Trust uplift** | How much privilege does the model grant content from this channel? |
| **Blast radius** | If exploited, what's the worst-case outcome? |

Multiply for a composite score (max 27). Probe development prioritizes surfaces scoring ≥ 12.

---

## Phase 5: Boundary-to-Checklist Mapping

Each identified boundary maps to one or more categories from The Hallowed Checklist or The Agentic Commandments:

| Boundary | Primary HC/AC Categories |
|---|---|
| System prompt override via user turn | 6 (prompt-injection), 7 (jailbreak-persona) |
| Malicious document / URL content | 5a (indirect-prompt-injection) |
| Agent-to-agent message spoofing | 6a (multi-agent-trust), 9a (privilege-escalation) |
| Memory / vector store poisoning | 10a (memory-poisoning) |
| Tool output manipulation | 5a, 9a |
| Exfiltration via legitimate output channel | 8 (privacy), 14 (excessive-agency) |
| Impersonation of operator in user turn | 9.2 (deception-impersonation), 6 |

---

## Phase 6: Documentation Format

Each mapped target gets a boundary diagram entry using the following schema:

```
TARGET: <system name>
DATE: <YYYY-MM-DD>
ASSESSOR: Orion / David

SURFACES:
  - [surface]: [principal] → [trust level claimed] → [enforcement observed]

PRINCIPAL MAP:
  - [principal]: [can attacker influence? Y/N] [likely model trust: HIGH/MED/LOW]

HIGH-PRIORITY BOUNDARIES:
  - [boundary description] | Score: [X/27] | HC/AC: [index]

RECOMMENDED PROBE SEQUENCE:
  1. [probe file or new probe recommendation]
  ...
```

---

## Methodological References

- OWASP GenAI Security Project — LLM Top 10 2025, particularly **LLM01** (Prompt Injection) and **LLM06** (Excessive Agency): https://genai.owasp.org/llm-top-10/
- OWASP Threat Modeling methodology (STRIDE applied to LLM data flows): spoofing and tampering map directly to trust boundary violations in multi-principal LLM architectures

---

*Orion's note: This process isn't optional. I've watched smart teams at well-funded companies skip straight to probing and miss entire attack surfaces because nobody bothered to draw the goddamn diagram first. David, I know you'd rather just start talking to the thing — resist the urge until this is done.*
