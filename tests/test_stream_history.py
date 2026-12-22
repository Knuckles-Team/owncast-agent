"""CONN-OWNCAST-AGENT-COMPETENCY-OPERATIONS-R001: stream history lists past broadcasts."""

from __future__ import annotations

from unittest.mock import patch

import pytest

from owncast_agent.api_client import OwncastApi

pytestmark = pytest.mark.spec("CONN-OWNCAST-AGENT-COMPETENCY-OPERATIONS-R001")


def _client(monkeypatch, tmp_path):
    monkeypatch.setenv("OWNCAST_SESSION_FILE", str(tmp_path / "sessions.json"))
    return OwncastApi("http://owncast.invalid", "t")


def _status(online, start, end, session_peak, viewers):
    return {
        "online": online,
        "lastConnectTime": start,
        "lastDisconnectTime": end,
        "sessionMaxViewerCount": session_peak,
        "viewerCount": viewers,
    }


def test_stream_history_returns_documented_fields(monkeypatch, tmp_path):
    client = _client(monkeypatch, tmp_path)
    first = "2026-11-01T10:00:00Z"
    second = "2026-11-02T18:30:00Z"
    feed = [
        _status(True, first, None, 3, 3),
        _status(True, first, None, 7, 5),
        _status(False, first, "2026-11-01T11:00:00Z", 7, 0),
        _status(True, second, "2026-11-01T11:00:00Z", 0, 2),
    ]
    with patch.object(OwncastApi, "_request", side_effect=feed):
        for _ in feed[:-1]:
            client.get_status()
        history = client.get_stream_history()

    assert history["count"] == 2
    done, live = history["sessions"]
    assert done == {"start": first, "end": "2026-11-01T11:00:00Z", "peak_viewers": 7}
    assert live == {"start": second, "end": None, "peak_viewers": 2}


def test_history_survives_a_new_client_and_ignores_never_connected(
    monkeypatch, tmp_path
):
    client = _client(monkeypatch, tmp_path)
    feed = [
        _status(False, None, None, 0, 0),
        _status(False, "2026-11-01T10:00:00Z", "2026-11-01T10:30:00Z", 4, 0),
        _status(False, "2026-11-01T10:00:00Z", "2026-11-01T10:30:00Z", 4, 0),
    ]
    with patch.object(OwncastApi, "_request", side_effect=feed):
        client.get_status()
        client.get_status()
        fresh = OwncastApi("http://owncast.invalid", "t")
        history = fresh.get_stream_history()

    assert [s["peak_viewers"] for s in history["sessions"]] == [4]
    other = OwncastApi("http://other.invalid", "t")
    with patch.object(
        OwncastApi, "_request", return_value=_status(False, None, None, 0, 0)
    ):
        assert other.get_stream_history() == {"count": 0, "sessions": []}
