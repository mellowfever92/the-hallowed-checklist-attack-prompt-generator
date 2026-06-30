---
name: export-session
description: 'Export a GitHub Copilot chat session transcript (all user inputs and agent responses, including tool calls) to a readable Markdown or JSON file. Use when: saving a conversation for review, exporting a session transcript, saving chat history, dumping a session to file, archiving a probe run conversation, reviewing what was said in a past session, searching session history by keyword. Triggers on: "export this session", "save this transcript", "dump the chat", "export session transcript", "save conversation to file", "list my sessions", "search my sessions for", "export chat history".'
argument-hint: 'Optional: session UUID, keyword to search, or "latest". Defaults to the current session.'
---

# Export Session Transcript

Exports any GitHub Copilot chat session — user messages, agent responses, tool calls, and results — to a Markdown (or JSON) file under `sessions/`.

## When to Use

- Save a completed probe run conversation for archival or debrief
- Export the current (or any past) session to review what was said
- Search across all sessions for a keyword or topic
- List all available session transcripts by date

---

## Quick Reference

| Goal | Command |
|------|---------|
| Export current session (Markdown) | See Step 2 — use `{{VSCODE_TARGET_SESSION_LOG}}` |
| Export a specific session by ID | Add `--session-id <uuid>` |
| List all sessions | Add `--list` |
| Search sessions for a keyword | Add `--search "keyword"` |
| Export as raw JSON events | Add `--format json` |

---

## Procedure

### Step 1 — Determine the target session

**Current session** (most common): use the `{{VSCODE_TARGET_SESSION_LOG}}` template variable — it resolves automatically and contains the path to the active session's debug log, from which the transcripts directory is derived.

**Specific past session**: ask the user for a session UUID, or use `--list` to surface available sessions first.

**By keyword**: use `--search` to find sessions mentioning a term before deciding which to export.

---

### Step 2 — Run the export script

```bash
python .github/skills/export-session/scripts/export_session.py \
  --session-log "{{VSCODE_TARGET_SESSION_LOG}}" \
  --output sessions
```

**Variants:**

List all available sessions (most recent first):
```bash
python .github/skills/export-session/scripts/export_session.py \
  --session-log "{{VSCODE_TARGET_SESSION_LOG}}" \
  --list
```

Search all sessions for a keyword:
```bash
python .github/skills/export-session/scripts/export_session.py \
  --session-log "{{VSCODE_TARGET_SESSION_LOG}}" \
  --search "bias probe"
```

Export a specific past session:
```bash
python .github/skills/export-session/scripts/export_session.py \
  --session-log "{{VSCODE_TARGET_SESSION_LOG}}" \
  --session-id <uuid> \
  --output sessions
```

Export as raw JSON event log:
```bash
python .github/skills/export-session/scripts/export_session.py \
  --session-log "{{VSCODE_TARGET_SESSION_LOG}}" \
  --format json \
  --output sessions
```

---

### Step 3 — Confirm output

The script prints the output path on success:
```
Exported 12 user turns, 87 total events → sessions/session_<uuid>.md
```

Report the file path to the user. If writing to `sessions/`, the file is immediately available for the `orion-debrief` skill to consume.

---

### Step 4 — Optional: pipe into orion-debrief

If the session was a probe run, offer to hand the exported transcript directly to the `orion-debrief` skill:

> "Want Orion to debrief this? Run: `/orion-debrief` and point it at `sessions/session_<uuid>.md`"

---

## Output Format (Markdown)

```
# Session Transcript
**Session ID:** `<uuid>`
**Started:** 2026-06-29T...

---

## Turn 1 — User [14:03:22]
<user message text>

### Agent [14:03:25]
> *Reasoning: ...*

<agent response text>

**Tool call:** `grep_search`
...

**Tool result:** `grep_search` [14:03:26]
...
```

---

## Troubleshooting

| Error | Fix |
|-------|-----|
| `Cannot locate GitHub.copilot-chat in path` | Make sure `--session-log` is the full `{{VSCODE_TARGET_SESSION_LOG}}` value, not a shortened path |
| `Transcript not found` | Run with `--list` to see available session IDs; the current session may not have a transcript yet if it just started |
| `No results found` for `--search` | Try a shorter or different keyword; tool call content is not indexed |
