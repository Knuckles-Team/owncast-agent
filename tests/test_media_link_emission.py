"""CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R006: the stream history carries the media-library-link key edge."""

from __future__ import annotations

import asyncio
from types import SimpleNamespace
from typing import Any
from unittest.mock import patch

import pytest
from scion_sdk.ingest import ContractSource
from scion_sdk.ingest.live_declaration import load_declaration
from scion_sdk.ingest.source_sync import SourceCheckpointState, SourceSyncRunner
from scion_sdk.links import (
    declaration_problem,
    get_contract,
    key_node_id,
    normalize_key,
)

from owncast_agent.api_client import OwncastApi

pytestmark = pytest.mark.spec("CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R006")

CONTRACT_NAME = "media-library-link"


def _status(start: str, title: str | None) -> dict[str, Any]:
    status: dict[str, Any] = {
        "online": False,
        "lastConnectTime": start,
        "lastDisconnectTime": start,
        "sessionMaxViewerCount": 1,
        "viewerCount": 0,
    }
    if title is not None:
        status["streamTitle"] = title
    return status


class _Session:
    def __init__(self, feed: list[dict[str, Any]], session_file: Any) -> None:
        self._feed = feed
        self._file = session_file

    async def call_tool(self, name: str, arguments: Any) -> Any:
        assert name == "owncast_get_stream_history"
        client = OwncastApi("http://owncast.invalid", "t")
        with (
            patch.dict("os.environ", {"OWNCAST_SESSION_FILE": str(self._file)}),
            patch.object(
                OwncastApi, "_request", side_effect=[*self._feed, self._feed[-1]]
            ),
        ):
            for _ in self._feed:
                client.get_status()
            return client.get_stream_history()

    async def tool_is_read_only(self, name: str) -> bool:
        return True


class _Ingest:
    def __init__(self) -> None:
        self.changes: list[Any] = []

    async def submit(self, binding: Any, changes: Any) -> Any:
        self.changes.append(changes)
        return SimpleNamespace(batch_digest="d" * 64)


class _Checkpoints:
    async def load(self, connector: str, source_id: str) -> Any:
        return SourceCheckpointState(connector=connector, source_id=source_id), 0

    async def store(self, state: Any, version: int) -> int:
        return version + 1


def _spec() -> Any:
    declaration = load_declaration("owncast_agent")
    return next(
        s for s in declaration.sources if s.source_id == "owncast-stream-history"
    )


def _sync(feed: list[dict[str, Any]], tmp_path: Any) -> tuple[Any, Any]:
    ingest = _Ingest()
    runner = SourceSyncRunner(
        connector="owncast-mcp",
        server="owncast-mcp",
        session=_Session(feed, tmp_path / "sessions.json"),
        ingest=ingest,
        checkpoints=_Checkpoints(),
        contract=ContractSource(digest="0" * 64),
    )
    report = asyncio.run(runner.sync(_spec(), mode="full"))
    return report, ingest


def test_the_declared_edge_names_the_contract_and_the_peer_role() -> None:
    spec = _spec()
    (edge,) = spec.edges
    assert (edge.contract, edge.role, edge.relationship) == (
        CONTRACT_NAME,
        "peer",
        "hasLinkKey",
    )
    assert declaration_problem(CONTRACT_NAME, "peer", spec.record_type) is None


def test_a_titled_broadcast_carries_the_key_the_contract_mints(tmp_path: Any) -> None:
    start = "2026-11-01T10:00:00Z"
    report, ingest = _sync([_status(start, "Friday Night Stream")], tmp_path)
    contract = get_contract(CONTRACT_NAME)
    key = normalize_key(contract, "stream|Friday Night Stream|2026")
    node = key_node_id(contract, key)
    (changes,) = ingest.changes
    assert [(r.source.id, r.target, r.relationship) for r in changes.relationships] == [
        (start, node, "hasLinkKey")
    ]
    key_nodes = {e.id: e for e in changes.entities if e.node_type == "LinkKey"}
    assert key_nodes[node].properties == {"contract": CONTRACT_NAME, "key": key}
    assert report.link_refusals == 0


def test_title_case_and_punctuation_reach_the_same_key_node(tmp_path: Any) -> None:
    _, ingest = _sync(
        [
            _status("2026-11-01T10:00:00Z", "Friday Night Stream"),
            _status("2026-11-08T10:00:00Z", "  FRIDAY night stream! "),
        ],
        tmp_path,
    )
    (changes,) = ingest.changes
    assert len({r.target for r in changes.relationships}) == 1
    assert len(changes.relationships) == 2


def test_an_untitled_broadcast_takes_no_key(tmp_path: Any) -> None:
    report, ingest = _sync([_status("2026-11-01T10:00:00Z", None)], tmp_path)
    (changes,) = ingest.changes
    assert changes.relationships == ()
    assert report.link_refusals == 0
    assert report.submitted == 1


def test_an_unusable_key_is_refused_for_that_edge_only(tmp_path: Any) -> None:
    report, ingest = _sync(
        [
            _status("2026-11-01T10:00:00Z", "Friday Night Stream"),
            _status("2026-11-02T10:00:00Z", "!!!"),
        ],
        tmp_path,
    )
    assert report.state == "completed"
    assert report.link_refusals == 1
    assert [s.record_id for s in report.link_refusal_samples] == [
        "2026-11-02T10:00:00Z"
    ]
    assert report.link_refusal_samples[0].code == "LINK_KEY_INVALID"
    (changes,) = ingest.changes
    assert {r.source.id for r in changes.relationships} == {"2026-11-01T10:00:00Z"}
    assert len([e for e in changes.entities if e.node_type == "MediaItem"]) == 2


def test_the_served_resource_carries_the_contract_edge() -> None:
    import json

    from fastmcp import Client
    from scion_sdk.connector import build_server

    _, mcp = build_server("owncast_agent", command_args=[])

    async def read() -> Any:
        async with Client(mcp) as client:
            return json.loads(
                (await client.read_resource("connector://resources"))[0].text
            )

    served = asyncio.run(read())
    source = next(
        s for s in served["sources"] if s["source_id"] == "owncast-stream-history"
    )
    (edge,) = source["edges"]
    assert (edge["contract"], edge["role"], edge["relationship"]) == (
        CONTRACT_NAME,
        "peer",
        "hasLinkKey",
    )
