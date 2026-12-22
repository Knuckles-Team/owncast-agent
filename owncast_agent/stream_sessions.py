"""Persisted broadcast sessions: start, end and peak viewers of each stream.

Owncast reports only the current (or latest) session. This log folds each
observed ``/status`` payload into a small JSON file, so past broadcasts stay
listable. A broadcast that starts and ends between two observations is not
seen. The file holds no credentials, only timestamps and viewer counts.
"""

from __future__ import annotations

import json
import os
import tempfile
import threading
from datetime import datetime
from pathlib import Path
from typing import Any

from owncast_agent.media_link import LINK_KEY_FIELD, media_link_key

SESSION_FILE_ENV = "OWNCAST_SESSION_FILE"
MAX_SESSIONS = 5_000

_LOCK = threading.Lock()


def default_path() -> Path:
    configured = os.environ.get(SESSION_FILE_ENV, "").strip()
    if configured:
        return Path(configured).expanduser()
    state = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
    return Path(state) / "owncast-agent" / "sessions.json"


def _moment(value: Any) -> datetime | None:
    if not isinstance(value, str) or not value:
        return None
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError:
        return None
    return parsed if parsed.tzinfo else parsed.replace(tzinfo=None)


def _count(value: Any) -> int:
    return value if isinstance(value, int) and value > 0 else 0


class StreamSessions:
    """One instance's sessions, keyed by the connect time Owncast reports."""

    def __init__(self, instance: str, path: Path | None = None) -> None:
        self.instance = instance
        self.path = path or default_path()

    def _load(self) -> dict[str, dict[str, dict[str, Any]]]:
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            return {}
        if not isinstance(data, dict):
            raise ValueError("session file is not a JSON object")
        return data

    def _save(self, data: dict[str, Any]) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        descriptor, temporary = tempfile.mkstemp(dir=self.path.parent, suffix=".tmp")
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8") as handle:
                json.dump(data, handle, sort_keys=True)
            os.chmod(temporary, 0o600)
            os.replace(temporary, self.path)
        except BaseException:
            Path(temporary).unlink(missing_ok=True)
            raise

    def observe(self, status: dict[str, Any]) -> None:
        """Fold one ``/status`` payload into the persisted sessions."""
        start = status.get("lastConnectTime")
        if not isinstance(start, str) or _moment(start) is None:
            return
        online = bool(status.get("online"))
        with _LOCK:
            data = self._load()
            sessions = data.setdefault(self.instance, {})
            record = sessions.get(start) or {"start": start, "end": None, "peak": 0}
            peak = max(record["peak"], _count(status.get("sessionMaxViewerCount")))
            if online:
                peak = max(peak, _count(status.get("viewerCount")))
                record["end"] = None
            else:
                ended, began = _moment(status.get("lastDisconnectTime")), _moment(start)
                if ended is not None and began is not None and ended >= began:
                    record["end"] = status["lastDisconnectTime"]
            record["peak"] = peak
            title = status.get("streamTitle")
            if isinstance(title, str) and title.strip():
                record["title"] = title.strip()
            sessions[start] = record
            for stale in sorted(sessions, key=lambda key: _moment(key) or datetime.min)[
                : max(0, len(sessions) - MAX_SESSIONS)
            ]:
                del sessions[stale]
            self._save(data)

    def history(self) -> list[dict[str, Any]]:
        """Every recorded broadcast, oldest first."""
        with _LOCK:
            sessions = self._load().get(self.instance, {})
        return [
            _entry(r)
            for r in sorted(
                sessions.values(), key=lambda r: _moment(r["start"]) or datetime.min
            )
        ]


def _entry(record: dict[str, Any]) -> dict[str, Any]:
    """One history entry; a titled broadcast also carries its media link key."""
    entry: dict[str, Any] = {
        "start": record["start"],
        "end": record["end"],
        "peak_viewers": record["peak"],
    }
    title = record.get("title")
    if title:
        entry["title"] = title
        key = media_link_key(title, record["start"])
        if key is not None:
            entry[LINK_KEY_FIELD] = key
    return entry
