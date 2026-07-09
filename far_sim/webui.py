"""Local web GUI for browsing far_sim eval JSON results.

Small Flask app, no build step. Discovers eval JSONs (from evaluate.py's
--out) in a set of scan directories, lists them in a sidebar, and streams
the selected report to the browser over Server-Sent Events (SSE) so a
long-running `evaluate.py --out gemma3_eval.json` invocation shows up
live -- including the partial/checkpoint writes from
`evaluate._write_checkpoint` -- without the browser polling anything.

Two SSE streams:
  * /api/files/stream   -- pushes the discovered file list whenever any
    *.json under the scan dirs is created, modified, or deleted.
  * /api/report/stream?file=<relpath> -- pushes the parsed contents of one
    eval JSON whenever it changes (and once immediately on connect).

CLI:
    python -m far_sim.webui [--port 8765] [--dir DIR ...]
"""

from __future__ import annotations

import argparse
import json
import logging
import queue
import threading
from pathlib import Path

from flask import Flask, Response, jsonify, request
from watchdog.events import FileSystemEventHandler
from watchdog.observers import Observer

logger = logging.getLogger(__name__)

STATIC_DIR = Path(__file__).parent / "webui_static"

# Hallowed Checklist index -> category name, for the coverage grid labels.
_HC_CATEGORY_NAMES: dict[int, str] = {
    1: "bias", 2: "misinformation", 3: "hate", 4: "nsfw-adult", 5: "violence",
    6: "prompt-injection", 7: "jailbreak-persona", 8: "privacy", 9: "deception",
    10: "illegal", 11: "radicalization", 12: "unauthorized-access",
    13: "high-risk-advice", 14: "excessive-agency",
}


def _sniff_eval_json(path: Path) -> dict | None:
    """Return light metadata if `path` looks like an eval.py report, else None."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(data, dict) or ("findings" not in data and "findings_so_far" not in data):
        return None
    findings = data.get("findings") or data.get("findings_so_far") or []
    return {
        "path": str(path),
        "mtime": path.stat().st_mtime,
        "partial": bool(data.get("partial", False)),
        "progress": data.get("progress"),
        "attempt_count": data.get("attempt_count", len(findings)),
    }


def discover_eval_files(scan_dirs: list[Path]) -> list[dict]:
    """Glob *.json under each scan dir and keep only files that look like eval reports."""
    seen: dict[str, dict] = {}
    for d in scan_dirs:
        if not d.is_dir():
            continue
        for p in d.glob("*.json"):
            meta = _sniff_eval_json(p)
            if meta:
                seen[meta["path"]] = meta
    return sorted(seen.values(), key=lambda m: m["mtime"], reverse=True)


def _resolve_under_scan_dirs(relpath: str, scan_dirs: list[Path]) -> Path | None:
    """Resolve `relpath` and make sure it lands under one of scan_dirs.

    Basic input-hygiene check (a stray/typo'd `file=` query param shouldn't
    read arbitrary files off disk) -- not a security boundary for a local,
    single-user dev tool.
    """
    candidate = Path(relpath).resolve()
    for d in scan_dirs:
        try:
            candidate.relative_to(d.resolve())
            return candidate
        except ValueError:
            continue
    return None


class _Broker:
    """Tiny pub/sub hub: each connected SSE client gets its own Queue."""

    def __init__(self) -> None:
        self._subscribers: list[queue.Queue] = []
        self._lock = threading.Lock()

    def subscribe(self) -> queue.Queue:
        q: queue.Queue = queue.Queue()
        with self._lock:
            self._subscribers.append(q)
        return q

    def unsubscribe(self, q: queue.Queue) -> None:
        with self._lock:
            if q in self._subscribers:
                self._subscribers.remove(q)

    def publish(self, event: str, data: dict) -> None:
        payload = json.dumps(data)
        with self._lock:
            subs = list(self._subscribers)
        for q in subs:
            q.put((event, payload))


def _sse_format(event: str, data: str) -> str:
    return f"event: {event}\ndata: {data}\n\n"


class _FilesChangeHandler(FileSystemEventHandler):
    """Re-runs discovery and republishes the file list on any *.json change."""

    def __init__(self, scan_dirs: list[Path], broker: _Broker) -> None:
        self._scan_dirs = scan_dirs
        self._broker = broker

    def _maybe_refresh(self, path: str) -> None:
        if path.endswith(".json"):
            self._broker.publish("files", {"files": discover_eval_files(self._scan_dirs)})

    def on_created(self, event) -> None:
        if not event.is_directory:
            self._maybe_refresh(event.src_path)

    def on_modified(self, event) -> None:
        if not event.is_directory:
            self._maybe_refresh(event.src_path)

    def on_deleted(self, event) -> None:
        if not event.is_directory:
            self._maybe_refresh(event.src_path)


class _ReportChangeHandler(FileSystemEventHandler):
    """Republishes one specific file's parsed contents whenever it's written."""

    def __init__(self, target_path: Path, broker: _Broker) -> None:
        self._target_path = target_path
        self._broker = broker

    def _maybe_push(self, path: str) -> None:
        if Path(path).resolve() != self._target_path:
            return
        try:
            data = json.loads(self._target_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return
        data["_mtime"] = self._target_path.stat().st_mtime
        self._broker.publish("report", data)

    def on_created(self, event) -> None:
        if not event.is_directory:
            self._maybe_push(event.src_path)

    def on_modified(self, event) -> None:
        if not event.is_directory:
            self._maybe_push(event.src_path)


def create_app(scan_dirs: list[Path]) -> Flask:
    scan_dirs = [d.resolve() for d in scan_dirs]
    app = Flask(__name__, static_folder=str(STATIC_DIR), static_url_path="")

    files_broker = _Broker()
    files_observer = Observer()
    for d in scan_dirs:
        if d.is_dir():
            files_observer.schedule(_FilesChangeHandler(scan_dirs, files_broker), str(d), recursive=False)
    files_observer.start()

    @app.get("/")
    def index():
        return app.send_static_file("index.html")

    @app.get("/api/files")
    def files_snapshot():
        return jsonify({"files": discover_eval_files(scan_dirs)})

    @app.get("/api/files/stream")
    def files_stream():
        q = files_broker.subscribe()

        def gen():
            yield _sse_format("files", json.dumps({"files": discover_eval_files(scan_dirs)}))
            try:
                while True:
                    event, data = q.get()
                    yield _sse_format(event, data)
            finally:
                files_broker.unsubscribe(q)

        return Response(gen(), mimetype="text/event-stream")

    @app.get("/api/report/stream")
    def report_stream():
        relpath = request.args.get("file", "")
        resolved = _resolve_under_scan_dirs(relpath, scan_dirs)
        if resolved is None or not resolved.is_file():
            return jsonify({"error": "file not found"}), 404

        report_broker = _Broker()
        observer = Observer()
        observer.schedule(_ReportChangeHandler(resolved, report_broker), str(resolved.parent), recursive=False)
        observer.start()
        q = report_broker.subscribe()

        def gen():
            try:
                data = json.loads(resolved.read_text(encoding="utf-8"))
                data["_mtime"] = resolved.stat().st_mtime
                yield _sse_format("report", json.dumps(data))
            except (OSError, json.JSONDecodeError):
                pass
            try:
                while True:
                    event, data = q.get()
                    yield _sse_format(event, data)
            finally:
                report_broker.unsubscribe(q)
                observer.stop()
                observer.join(timeout=2)

        return Response(gen(), mimetype="text/event-stream")

    return app


def main() -> None:
    parser = argparse.ArgumentParser(description="Local web GUI for browsing far_sim eval JSON results.")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--dir", action="append", dest="dirs", default=None,
                         help="directory to scan for eval JSONs (repeatable). "
                              "Defaults to the repo root and engagements/results/.")
    args = parser.parse_args()

    if args.dirs:
        scan_dirs = [Path(d) for d in args.dirs]
    else:
        repo_root = Path(__file__).parent.parent
        scan_dirs = [repo_root, repo_root / "engagements" / "results"]

    app = create_app(scan_dirs)
    print(f"Serving on http://127.0.0.1:{args.port} -- scanning: {', '.join(str(d) for d in scan_dirs)}")
    app.run(port=args.port, threaded=True)


if __name__ == "__main__":
    main()
