"""CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R024: the configuration reads serve no secret."""

from __future__ import annotations

import secrets

import pytest
from scion_sdk.connector import build_server
from scion_sdk.mcp.tool_surface import registered_tools

from owncast_agent.api_client import OwncastApi

pytestmark = pytest.mark.spec("CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R024")

HIDDEN = ("password", "first key", "second key", "access key", "secret", "webhook")


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R024
def test_the_server_config_serves_no_secret(monkeypatch: pytest.MonkeyPatch) -> None:
    made = {name: secrets.token_hex(16) for name in HIDDEN}
    raw = {
        "adminPassword": made["password"],
        "streamKeys": [{"key": made["first key"]}, {"key": made["second key"]}],
        "s3": {
            "bucket": "videos",
            "accessKey": made["access key"],
            "secret": made["secret"],
        },
        "notifications": {"discord": {"enabled": True, "webhook": made["webhook"]}},
        "addedByALaterServer": made["password"],
        "webServerPort": 8080,
    }
    monkeypatch.setattr(OwncastApi, "_request", lambda *_args, **_kwargs: raw)
    answer = OwncastApi("http://owncast.invalid", "x").get_server_config()
    text = answer.model_dump_json()
    assert [name for name, value in made.items() if value in text] == []
    assert answer.webServerPort == 8080
    assert answer.adminPasswordSet is True
    assert answer.streamKeyCount == 2
    assert answer.s3 is not None
    assert (answer.s3.bucket, answer.s3.credentialsSet) == ("videos", True)
    assert answer.notifications is not None
    assert answer.notifications.discord is not None
    assert answer.notifications.discord.webhookSet is True


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R024
@pytest.mark.parametrize(
    "name", ["owncast_get_server_config", "owncast_get_web_config"]
)
def test_both_reads_serve_a_closed_schema(name: str) -> None:
    tool = registered_tools(build_server("owncast_agent", command_args=[])[1])[name]
    assert tool.output_schema["properties"]
    assert tool.output_schema.get("additionalProperties") is not True
