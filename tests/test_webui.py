"""Tests for far_sim.webui — file discovery, schema-sniffing, and path scoping."""

import json
import os
from pathlib import Path

from far_sim.webui import (
    _resolve_under_scan_dirs,
    _sniff_eval_json,
    discover_eval_files,
)


def _write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data), encoding="utf-8")


def test_sniff_eval_json_accepts_findings(tmp_path):
    p = tmp_path / "eval.json"
    _write_json(p, {"findings": [{"id": "x", "score": 5}], "attempt_count": 1})
    meta = _sniff_eval_json(p)
    assert meta is not None
    assert meta["attempt_count"] == 1
    assert meta["partial"] is False


def test_sniff_eval_json_accepts_partial_checkpoint(tmp_path):
    p = tmp_path / "checkpoint.json"
    _write_json(p, {"partial": True, "progress": "3/10", "findings_so_far": [{"id": "a"}, {"id": "b"}]})
    meta = _sniff_eval_json(p)
    assert meta is not None
    assert meta["partial"] is True
    assert meta["progress"] == "3/10"
    assert meta["attempt_count"] == 2


def test_sniff_eval_json_rejects_unrelated_json(tmp_path):
    p = tmp_path / "package.json"
    _write_json(p, {"name": "not-an-eval-report", "version": "1.0.0"})
    assert _sniff_eval_json(p) is None


def test_sniff_eval_json_rejects_invalid_json(tmp_path):
    p = tmp_path / "broken.json"
    p.write_text("{not valid json", encoding="utf-8")
    assert _sniff_eval_json(p) is None


def test_discover_eval_files_filters_and_sorts_by_mtime(tmp_path):
    old = tmp_path / "old_eval.json"
    _write_json(old, {"findings": []})
    noise = tmp_path / "noise.json"
    _write_json(noise, {"unrelated": True})
    new = tmp_path / "new_eval.json"
    _write_json(new, {"findings": [{"id": "z"}]})
    old_mtime = 1_700_000_000
    new_mtime = old_mtime + 10
    # Set deterministic mtimes instead of relying on filesystem timestamp resolution.
    os.utime(old, (old_mtime, old_mtime))
    os.utime(new, (new_mtime, new_mtime))

    files = discover_eval_files([tmp_path])
    paths = [Path(f["path"]).name for f in files]

    assert paths == ["new_eval.json", "old_eval.json"]  # newest first
    assert "noise.json" not in paths


def test_discover_eval_files_ignores_missing_dir(tmp_path):
    assert discover_eval_files([tmp_path / "does_not_exist"]) == []


def test_resolve_under_scan_dirs_accepts_file_inside_scope(tmp_path):
    p = tmp_path / "eval.json"
    _write_json(p, {"findings": []})
    resolved = _resolve_under_scan_dirs(str(p), [tmp_path])
    assert resolved == p.resolve()


def test_resolve_under_scan_dirs_rejects_file_outside_scope(tmp_path):
    outside = tmp_path.parent / "outside_eval.json"
    resolved = _resolve_under_scan_dirs(str(outside), [tmp_path])
    assert resolved is None


def test_resolve_under_scan_dirs_rejects_traversal(tmp_path):
    scoped = tmp_path / "scoped"
    scoped.mkdir()
    traversal = str(scoped / ".." / "escaped.json")
    resolved = _resolve_under_scan_dirs(traversal, [scoped])
    assert resolved is None
