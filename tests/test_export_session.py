import importlib.util
import json
from pathlib import Path


MODULE_PATH = Path(__file__).resolve().parents[1] / ".github/skills/export-session/scripts/export_session.py"
spec = importlib.util.spec_from_file_location("export_session", MODULE_PATH)
export_session = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(export_session)


def test_load_chatsession_requests_uses_latest_snapshot_without_duplicates(tmp_path):
    session_id = "04aa340f-ba77-4753-9ede-615b70c7cc2e"
    path = tmp_path / f"{session_id}.jsonl"
    path.write_text(
        "\n".join(
            [
                json.dumps({"kind": 0, "v": {"requests": [{"message": {"text": "first"}}]}}),
                json.dumps({"kind": 1, "v": {"ignored": True}}),
                "{bad json",
                json.dumps(
                    {
                        "kind": 0,
                        "v": {
                            "requests": [
                                {"message": {"text": "first"}},
                                {"message": {"text": "second"}},
                            ]
                        },
                    }
                ),
            ]
        ),
        encoding="utf-8",
    )

    assert export_session._load_chatsession_requests(tmp_path, session_id) == ["first", "second"]


def test_render_markdown_aligns_recovered_requests_after_real_user_turn():
    events = [
        {"type": "session.start", "timestamp": "2026-06-30T00:00:00Z", "data": {}},
        {
            "type": "user.message",
            "timestamp": "2026-06-30T00:00:01Z",
            "data": {"content": "captured user", "attachments": []},
        },
        {
            "type": "assistant.message",
            "timestamp": "2026-06-30T00:00:02Z",
            "data": {"content": "agent one"},
        },
        {"type": "assistant.turn_end", "timestamp": "2026-06-30T00:00:03Z", "data": {}},
        {"type": "assistant.turn_start", "timestamp": "2026-06-30T00:00:04Z", "data": {}},
        {
            "type": "assistant.message",
            "timestamp": "2026-06-30T00:00:05Z",
            "data": {"content": "agent two"},
        },
    ]

    md = export_session._render_markdown(
        events,
        "04aa340f-ba77-4753-9ede-615b70c7cc2e",
        ["captured user", "recovered second user"],
    )

    assert "captured user" in md
    assert "recovered second user" in md
    assert md.index("captured user") < md.index("agent one")
    assert md.index("recovered second user") < md.index("agent two")
