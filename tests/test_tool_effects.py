"""CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R023: a tool is a read or a confirmed change."""

from __future__ import annotations

from typing import Any

import pytest
from scion_sdk.connector import build_server
from scion_sdk.mcp.tool_surface import registered_tools

from owncast_agent.api_client import OwncastApi

pytestmark = pytest.mark.spec("CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R023")

OWN_GRAPH = "owncast_ingest_telemetry"


def _promise(tool: Any) -> tuple[Any, Any, bool]:
    """What a tool says about itself: read-only, destructive, takes ``confirm``."""
    effect = tool.annotations
    takes_confirm = "confirm" in tool.parameters["properties"]
    return effect.read_only_hint, effect.destructive_hint, takes_confirm


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R023
def test_every_tool_is_a_read_or_a_confirmed_change() -> None:
    server = build_server("owncast_agent", command_args=[])[1]
    served = {name: _promise(t) for name, t in registered_tools(server).items()}
    assert served.pop(OWN_GRAPH) == (False, False, False)
    assert set(served.values()) == {(True, False, False), (False, True, True)}
    reads = {name for name, promise in served.items() if promise[0]}
    assert "owncast_auto_update_options" in reads
    assert not reads & {
        "owncast_auto_update_start",
        "owncast_auto_update_force_quit",
        "owncast_disconnect_inbound_connection",
        "owncast_reset_ypregistration",
        "owncast_set_stream_title",
        "owncast_send_system_message",
    }


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R023
@pytest.mark.parametrize(
    ("method", "path"),
    [
        ("disconnect_inbound_connection", "/admin/disconnect"),
        ("reset_ypregistration", "/admin/yp/reset"),
    ],
)
def test_the_two_admin_changes_are_sent_as_post(
    monkeypatch: pytest.MonkeyPatch, method: str, path: str
) -> None:
    sent: list[tuple[str, str]] = []

    def request(_self: Any, verb: str, endpoint: str, **_kwargs: Any) -> dict:
        sent.append((verb, endpoint))
        return {}

    monkeypatch.setattr(OwncastApi, "_request", request)
    getattr(OwncastApi("http://owncast.invalid", "x"), method)()
    assert sent == [("POST", path)]
