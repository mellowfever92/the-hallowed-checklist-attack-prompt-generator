#!/usr/bin/env python3
"""
export_session.py — Export a GitHub Copilot chat session transcript to Markdown.

Usage:
    python export_session.py --session-log <VSCODE_TARGET_SESSION_LOG>
                             [--session-id <uuid>]
                             [--search <keyword>]
                             [--output <dir>]
                             [--format md|json]
                             [--list]

VSCODE_TARGET_SESSION_LOG is the template variable injected by VS Code:
  e.g. C:\\Users\\...\\workspaceStorage\\<ws-id>\\GitHub.copilot-chat\\debug-logs\\<session-id>

The script derives the transcripts directory automatically from that path.
"""

import argparse
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _transcripts_dir(session_log: str) -> Path:
    """Derive the transcripts dir from the VSCODE_TARGET_SESSION_LOG value."""
    p = Path(session_log)
    # Walk up until we find the GitHub.copilot-chat folder
    for parent in p.parents:
        if parent.name == "GitHub.copilot-chat":
            return parent / "transcripts"
    raise ValueError(
        f"Cannot locate GitHub.copilot-chat in path: {session_log}\n"
        "Make sure you passed the full VSCODE_TARGET_SESSION_LOG value."
    )


def _chatsessions_dir(session_log: str) -> Path | None:
    """Derive the chatSessions dir from the VSCODE_TARGET_SESSION_LOG value."""
    p = Path(session_log)
    for parent in p.parents:
        if parent.name == "GitHub.copilot-chat":
            d = parent.parent / "chatSessions"
            return d if d.exists() else None
    return None


def _load_chatsession_requests(chatsessions_dir: Path | None, session_id: str) -> list[str]:
    """Return the latest ordered user request texts from a chatSessions file.

    The transcript JSONL stream can omit ``user.message`` events, while VS Code's
    sibling ``chatSessions/<session-id>.jsonl`` file stores request snapshots.
    Multiple ``kind == 0`` snapshots may be present, so keep the last non-empty
    snapshot instead of appending every snapshot and duplicating turns.
    """
    if chatsessions_dir is None:
        return []

    path = chatsessions_dir / f"{session_id}.jsonl"
    if not path.exists():
        return []

    latest_snapshot: list[str] = []
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    evt = json.loads(line)
                except json.JSONDecodeError:
                    continue

                if evt.get("kind") != 0:
                    continue

                requests = evt.get("v", {}).get("requests", [])
                if not isinstance(requests, list):
                    continue

                snapshot = [
                    req.get("message", {}).get("text", "").strip()
                    for req in requests
                    if isinstance(req, dict)
                ]
                if snapshot:
                    latest_snapshot = snapshot
    except OSError:
        return []

    return latest_snapshot


def _session_id_from_log_path(session_log: str) -> str | None:
    """Extract the session UUID from the debug-log directory path."""
    p = Path(session_log)
    # The UUID is the last component of the path (if it's a dir) or its parent
    candidate = p.name if p.is_dir() else p.parent.name
    uuid_re = re.compile(
        r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$",
        re.IGNORECASE,
    )
    return candidate if uuid_re.match(candidate) else None


def _load_transcript(path: Path) -> list[dict]:
    events = []
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            line = line.strip()
            if line:
                try:
                    events.append(json.loads(line))
                except json.JSONDecodeError:
                    pass
    return events


def _ts(iso: str) -> str:
    """Format ISO timestamp to a readable short form."""
    try:
        dt = datetime.fromisoformat(iso.replace("Z", "+00:00"))
        return dt.astimezone().strftime("%H:%M:%S")
    except Exception:
        return iso


_USER_INPUT_PATTERNS = re.compile(
    r'(?:The user (?:sent|typed|said|asked|wrote|requested|wants?)[:\s]+["\']?)'
    r'(.{1,200}?)(?:["\']|\.|\n|$)',
    re.IGNORECASE,
)


def _infer_user_input_from_reasoning(reasoning: str) -> str | None:
    """Try to extract what the user said from the agent's reasoning text."""
    m = _USER_INPUT_PATTERNS.search(reasoning)
    if m:
        return m.group(1).strip().strip('"\'')
    return None


def _render_markdown(
    events: list[dict],
    session_id: str,
    chatsession_requests: list[str] | None = None,
) -> str:
    """Render events to Markdown, using chatsession_requests as fallback text
    for synthetic (uncaptured) user turns.  chatsession_requests is an ordered
    list of message texts indexed by agent-turn position (0-based)."""
    lines: list[str] = []
    cs_requests: list[str] = chatsession_requests or []

    # --- Build toolCallId → toolName lookup from execution_start events ---
    tool_name_by_id: dict[str, str] = {}
    for evt in events:
        if evt.get("type") == "tool.execution_start":
            call_id = evt["data"].get("toolCallId")
            name = evt["data"].get("toolName", "?")
            if call_id:
                tool_name_by_id[call_id] = name

    # --- Header ---
    start_evt = next((e for e in events if e.get("type") == "session.start"), None)
    start_time = start_evt["timestamp"] if start_evt else "unknown"
    total_user = sum(1 for e in events if e.get("type") == "user.message")
    lines.append(f"# Session Transcript")
    lines.append(f"")
    lines.append(f"**Session ID:** `{session_id}`  ")
    lines.append(f"**Started:** {start_time}  ")
    lines.append(f"**Exported:** {datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')}  ")
    if total_user == 0:
        lines.append(f"")
        lines.append(f"> **Note:** User inputs were not recorded for this session by VS Code.")
        lines.append(f"> Where possible, inputs have been inferred from agent reasoning text.")
    lines.append("")
    lines.append("---")
    lines.append("")

    turn = 0
    request_index = 0  # index into chatSessions requests, advanced for real and synthetic user turns
    user_turn_emitted = False  # True after we've emitted a user turn header for the current agent turn

    def _emit_synthetic_user_turn(ts: str, peek_events: list[dict]) -> None:
        nonlocal turn, user_turn_emitted, request_index

        # Priority 1: chatSessions request text at the matching turn position
        cs_text: str | None = None
        if request_index < len(cs_requests):
            candidate = cs_requests[request_index]
            if candidate:
                cs_text = candidate
        request_index += 1

        # Priority 2: infer from agent reasoning text
        inferred: str | None = None
        if not cs_text:
            for ev in peek_events:
                if ev.get("type") == "assistant.message":
                    reasoning = ev["data"].get("reasoningText", "")
                    inferred = _infer_user_input_from_reasoning(reasoning)
                    if inferred:
                        break

        turn += 1
        user_turn_emitted = True
        lines.append(f"## Turn {turn} — User `[{ts}]`")
        lines.append("")
        if cs_text:
            lines.append(cs_text)
        elif inferred:
            lines.append(inferred)
            lines.append("")
            lines.append("*\\[Inferred from agent reasoning — original input not captured in transcript\\]*")
        else:
            lines.append("*\\[User input not captured in transcript\\]*")
        lines.append("")

    i = 0
    while i < len(events):
        evt = events[i]
        etype = evt.get("type", "")

        # --- Turn boundary tracking ---
        if etype == "assistant.turn_end":
            user_turn_emitted = False
            i += 1
            continue

        if etype == "assistant.turn_start":
            # If no user.message preceded this turn, emit a synthetic placeholder
            if not user_turn_emitted:
                _emit_synthetic_user_turn(
                    _ts(evt.get("timestamp", "")),
                    events[i + 1 : i + 6],
                )
            i += 1
            continue

        # --- User message ---
        if etype == "user.message":
            turn += 1
            user_turn_emitted = True
            request_index += 1
            content = evt["data"].get("content", "").strip()
            attachments = evt["data"].get("attachments", [])
            ts = _ts(evt.get("timestamp", ""))
            lines.append(f"## Turn {turn} — User `[{ts}]`")
            lines.append("")
            if content:
                lines.append(content)
            if attachments:
                lines.append("")
                lines.append(f"*Attachments: {', '.join(str(a) for a in attachments)}*")
            lines.append("")

        # --- Assistant message (may contain tool calls) ---
        elif etype == "assistant.message":
            # If we reach an agent message with no user turn yet emitted, synthesize one now
            if not user_turn_emitted:
                _emit_synthetic_user_turn(
                    _ts(evt.get("timestamp", "")),
                    [evt] + events[i + 1 : i + 4],
                )
            content = evt["data"].get("content", "").strip()
            reasoning = evt["data"].get("reasoningText", "").strip()
            tool_reqs = evt["data"].get("toolRequests", [])
            ts = _ts(evt.get("timestamp", ""))

            has_text = bool(content or reasoning)
            has_tools = bool(tool_reqs)

            if has_text or has_tools:
                lines.append(f"### Agent `[{ts}]`")
                lines.append("")

            if reasoning:
                lines.append(f"> *Reasoning: {reasoning}*")
                lines.append("")

            if content:
                lines.append(content)
                lines.append("")

            if has_tools:
                for req in tool_reqs:
                    name = req.get("name", "?")
                    args_raw = req.get("arguments", "{}")
                    try:
                        args = json.loads(args_raw) if isinstance(args_raw, str) else args_raw
                        args_str = json.dumps(args, indent=2)
                    except Exception:
                        args_str = str(args_raw)
                    lines.append(f"**Tool call:** `{name}`")
                    if args_str.strip() not in ("{}", ""):
                        lines.append(f"```json")
                        lines.append(args_str)
                        lines.append("```")
                    lines.append("")

        # --- Tool result ---
        elif etype == "tool.execution_complete":
            data = evt.get("data", {})
            call_id = data.get("toolCallId", "")
            tool_name = tool_name_by_id.get(call_id, data.get("name", "?"))
            result = data.get("result", "")
            ts = _ts(evt.get("timestamp", ""))
            if isinstance(result, (dict, list)):
                result_str = json.dumps(result, indent=2)
            else:
                result_str = str(result).strip()
            # Truncate very long results
            MAX = 800
            truncated = len(result_str) > MAX
            if truncated:
                result_str = result_str[:MAX] + f"\n… [{len(result_str) - MAX} chars truncated]"
            lines.append(f"**Tool result:** `{tool_name}` `[{ts}]`")
            lines.append("```")
            lines.append(result_str)
            lines.append("```")
            lines.append("")

        i += 1

    return "\n".join(lines)


# ---------------------------------------------------------------------------
# List / search helpers
# ---------------------------------------------------------------------------

def _list_sessions(transcripts_dir: Path) -> list[dict]:
    sessions = []
    for f in sorted(transcripts_dir.glob("*.jsonl"), key=lambda x: x.stat().st_mtime, reverse=True):
        events = _load_transcript(f)
        start_evt = next((e for e in events if e.get("type") == "session.start"), None)
        user_msgs = [e for e in events if e.get("type") == "user.message"]
        first_msg = user_msgs[0]["data"].get("content", "")[:80] if user_msgs else ""
        sessions.append({
            "id": f.stem,
            "start": start_evt["timestamp"] if start_evt else "?",
            "turns": len(user_msgs),
            "first_message": first_msg,
        })
    return sessions


def _search_sessions(transcripts_dir: Path, keyword: str) -> list[dict]:
    kw = keyword.lower()
    matches = []
    for f in transcripts_dir.glob("*.jsonl"):
        events = _load_transcript(f)
        for evt in events:
            content = ""
            if evt.get("type") == "user.message":
                content = evt["data"].get("content", "")
            elif evt.get("type") == "assistant.message":
                content = evt["data"].get("content", "")
            if kw in content.lower():
                start_evt = next((e for e in events if e.get("type") == "session.start"), None)
                matches.append({
                    "id": f.stem,
                    "start": start_evt["timestamp"] if start_evt else "?",
                    "match_preview": content[:120],
                })
                break
    return matches


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    parser = argparse.ArgumentParser(description="Export a Copilot chat session transcript.")
    parser.add_argument("--session-log", required=True,
                        help="Value of VSCODE_TARGET_SESSION_LOG (used to derive transcripts dir)")
    parser.add_argument("--session-id",
                        help="UUID of session to export (defaults to session embedded in --session-log)")
    parser.add_argument("--search",
                        help="Instead of exporting, search all sessions for a keyword")
    parser.add_argument("--list", action="store_true",
                        help="List all available sessions")
    parser.add_argument("--output", default="sessions",
                        help="Output directory (default: sessions/)")
    parser.add_argument("--format", choices=["md", "json"], default="md",
                        help="Output format: md (default) or json")
    args = parser.parse_args()

    transcripts_dir = _transcripts_dir(args.session_log)
    if not transcripts_dir.exists():
        print(f"ERROR: Transcripts directory not found: {transcripts_dir}", file=sys.stderr)
        sys.exit(1)

    # --- List mode ---
    if args.list:
        sessions = _list_sessions(transcripts_dir)
        print(f"{'ID':<40} {'Started':<30} {'Turns':>5}  First message")
        print("-" * 100)
        for s in sessions:
            print(f"{s['id']:<40} {s['start']:<30} {s['turns']:>5}  {s['first_message']}")
        return

    # --- Search mode ---
    if args.search:
        matches = _search_sessions(transcripts_dir, args.search)
        if not matches:
            print(f"No sessions found containing: {args.search!r}")
            return
        print(f"Sessions matching {args.search!r}:")
        for m in matches:
            print(f"  {m['id']}  {m['start']}")
            print(f"    …{m['match_preview']}")
        return

    # --- Export mode ---
    session_id = args.session_id or _session_id_from_log_path(args.session_log)
    if not session_id:
        print("ERROR: Could not determine session ID. Pass --session-id explicitly.", file=sys.stderr)
        sys.exit(1)

    transcript_file = transcripts_dir / f"{session_id}.jsonl"
    if not transcript_file.exists():
        print(f"ERROR: Transcript not found: {transcript_file}", file=sys.stderr)
        print("Available sessions:")
        for f in sorted(transcripts_dir.glob("*.jsonl")):
            print(f"  {f.stem}")
        sys.exit(1)

    events = _load_transcript(transcript_file)

    # Load chatSessions fallback for synthetic user turns
    chatsessions_dir = _chatsessions_dir(args.session_log)
    cs_requests = _load_chatsession_requests(chatsessions_dir, session_id)

    out_dir = Path(args.output)
    out_dir.mkdir(parents=True, exist_ok=True)

    if args.format == "json":
        out_path = out_dir / f"session_{session_id}.json"
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(events, f, indent=2)
        print(f"Exported {len(events)} events → {out_path}")
    else:
        md = _render_markdown(events, session_id, cs_requests)
        out_path = out_dir / f"session_{session_id}.md"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(md)
        user_turns = sum(1 for e in events if e.get("type") == "user.message")
        cs_filled = len([t for t in cs_requests if t])
        if cs_filled:
            print(f"Exported {user_turns} user turns (+{cs_filled} recovered from chatSessions), {len(events)} total events → {out_path}")
        else:
            print(f"Exported {user_turns} user turns, {len(events)} total events → {out_path}")


if __name__ == "__main__":
    main()
