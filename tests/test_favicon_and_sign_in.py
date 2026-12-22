"""CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R022: the favicon and the sign-in form carry the caller's values."""

from __future__ import annotations

import importlib
import json
from unittest.mock import patch
from urllib.parse import parse_qs

import pytest
import requests
from scion_sdk.exceptions import RefusalError
from scion_sdk.mcp.tool_surface import registered_tools

from owncast_agent.api.api_client_base import BaseApiClient
from owncast_agent.api_client import OwncastApi

pytestmark = pytest.mark.spec("CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R022")

SIGN_IN = {
    "code": "c-1",
    "redirect_uri": "https://client.invalid/back",
    "client_id": "https://client.invalid/",
    "code_verifier": "v-1",
}


@pytest.fixture
def server() -> dict[str, str]:
    """The answer of the server; a test changes the version."""
    return {"versionNumber": "0.3.0"}


@pytest.fixture
def sent(
    monkeypatch: pytest.MonkeyPatch, server: dict[str, str]
) -> list[requests.PreparedRequest]:
    """Every request as it goes on the wire; the server answers 200."""
    wire: list[requests.PreparedRequest] = []

    def send(_self, request, **_kwargs):
        wire.append(request)
        answer = requests.Response()
        answer.status_code = 200
        answer._content = json.dumps(server).encode()
        return answer

    monkeypatch.setattr(requests.Session, "send", send)
    return wire


@pytest.fixture
def api() -> BaseApiClient:
    return OwncastApi("http://owncast.invalid", "x")


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R022
def test_the_favicon_is_sent_as_the_json_value(api, sent) -> None:
    api.set_favicon(favicon="data:image/png;base64,AAAA")
    request = sent[-1]
    assert request.method == "POST"
    assert request.url.endswith("/admin/config/favicon")
    assert request.headers["Content-Type"] == "application/json"
    assert json.loads(request.body) == {"value": "data:image/png;base64,AAAA"}


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R022
def test_an_older_server_is_refused_before_the_favicon_is_sent(
    api, sent, server
) -> None:
    server["versionNumber"] = "0.2.5"
    with pytest.raises(RefusalError, match="needs Owncast 0.3.0") as refused:
        api.set_favicon(favicon="data:image/png;base64,AAAA")
    assert refused.value.reason == "SERVER_TOO_OLD"
    assert [r.method for r in sent] == ["GET"]


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R022
def test_the_sign_in_is_sent_as_a_form(api, sent) -> None:
    api.handle_indie_auth_endpoint_post(**SIGN_IN)
    assert sent[0].method == "POST"
    assert sent[0].url.endswith("/auth/provider/indieauth")
    assert sent[0].headers["Content-Type"] == "application/x-www-form-urlencoded"
    assert parse_qs(sent[0].body) == {k: [v] for k, v in SIGN_IN.items()}


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R022
def test_both_tools_require_their_input(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("OWNCAST_URL", "http://owncast.invalid")
    monkeypatch.setenv("OWNCAST_ACCESS_TOKEN", "x")
    module = importlib.import_module("owncast_agent.mcp_server")
    with patch("sys.argv", ["c", "--transport", "stdio", "--auth-type", "none"]):
        tools = registered_tools(module.get_mcp_instance()[0])
    favicon = tools["owncast_set_favicon"].parameters
    sign_in = tools["owncast_handle_indie_auth_endpoint_post"].parameters
    assert "favicon" in favicon["required"]
    assert set(SIGN_IN) <= set(sign_in["required"])
