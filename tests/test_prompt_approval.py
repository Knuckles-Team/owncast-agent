"""Every prompt states what it changes and waits for approval on each destructive tool it names (CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R018)."""

from __future__ import annotations

import asyncio
import functools
import json
from pathlib import Path

import pytest

pytestmark = [pytest.mark.spec("CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R018")]

PROMPTS = Path(__file__).resolve().parents[1] / "owncast_agent" / "prompts"
MARK = "Changes and approval:"
#: Tools the audit found able to send, publish, delete, pay, sign or run code,
#: or to overwrite existing data. Each must carry the destructive declaration
#: so the caller's approval rules apply.
DECLARED_GATED = (
    "owncast_approve_follower",
    "owncast_auto_update_force_quit",
    "owncast_auto_update_start",
    "owncast_ban_ipaddress",
    "owncast_create_external_apiuser",
    "owncast_create_webhook",
    "owncast_delete_custom_emoji",
    "owncast_delete_external_apiuser",
    "owncast_delete_webhook",
    "owncast_disconnect_inbound_connection",
    "owncast_external_set_stream_title",
    "owncast_external_update_message_visibility",
    "owncast_register_fediverse_otprequest",
    "owncast_remote_follow",
    "owncast_reset_favicon",
    "owncast_reset_ypregistration",
    "owncast_send_chat_action",
    "owncast_send_federated_message",
    "owncast_send_integration_chat_message",
    "owncast_send_system_message",
    "owncast_send_system_message_to_connected_client",
    "owncast_send_user_message",
    "owncast_set_admin_password",
    "owncast_set_browser_notification_configuration",
    "owncast_set_chat_disabled",
    "owncast_set_chat_join_messages_enabled",
    "owncast_set_chat_require_authentication",
    "owncast_set_chat_slur_filter_enabled",
    "owncast_set_chat_spam_protection_enabled",
    "owncast_set_custom_color_variable_values",
    "owncast_set_custom_javascript",
    "owncast_set_custom_offline_message",
    "owncast_set_custom_styles",
    "owncast_set_directory_enabled",
    "owncast_set_disable_search_indexing",
    "owncast_set_discord_notification_configuration",
    "owncast_set_enable_established_chat_user_mode",
    "owncast_set_external_actions",
    "owncast_set_extra_page_content",
    "owncast_set_favicon",
    "owncast_set_federation_activity_private",
    "owncast_set_federation_block_domains",
    "owncast_set_federation_enabled",
    "owncast_set_federation_go_live_message",
    "owncast_set_federation_show_engagement",
    "owncast_set_federation_username",
    "owncast_set_ffmpeg_path",
    "owncast_set_forbidden_username_list",
    "owncast_set_hide_viewer_count",
    "owncast_set_logo",
    "owncast_set_nsfw",
    "owncast_set_rtmpserver_port",
    "owncast_set_s3_configuration",
    "owncast_set_server_name",
    "owncast_set_server_summary",
    "owncast_set_server_url",
    "owncast_set_server_welcome_message",
    "owncast_set_social_handles",
    "owncast_set_socket_host_override",
    "owncast_set_stream_keys",
    "owncast_set_stream_latency_level",
    "owncast_set_stream_output_variants",
    "owncast_set_stream_title",
    "owncast_set_suggested_username_list",
    "owncast_set_tags",
    "owncast_set_video_codec",
    "owncast_set_video_serving_endpoint",
    "owncast_set_web_server_ip",
    "owncast_set_web_server_port",
    "owncast_unban_ipaddress",
    "owncast_update_message_visibility",
    "owncast_update_message_visibility_admin",
    "owncast_update_user_enabled",
    "owncast_update_user_enabled_admin",
    "owncast_update_user_moderator",
    "owncast_upload_custom_emoji",
)


@functools.cache
def _served():
    from scion_sdk.connector import build_server

    mcp = build_server("owncast_agent", command_args=[])[1]
    return {tool.name: tool for tool in asyncio.run(mcp.list_tools())}


def _destructive(tools) -> set[str]:
    return {
        name
        for name, tool in tools.items()
        if getattr(tool.annotations, "destructive_hint", None) is True
    }


def _documents() -> dict[str, dict]:
    return {
        path.stem: json.loads(path.read_text(encoding="utf-8"))
        for path in sorted(PROMPTS.glob("*.json"))
    }


def approval_gaps(document: dict, destructive: set[str]) -> list[str]:
    """What a prompt lacks for the destructive tools it names."""
    agent = document.get("agent") or {}
    text = json.dumps(document)
    named = {t for t in destructive if t in text}
    listed = {
        entry.removeprefix("call ")
        for entry in (agent.get("guardrails") or {}).get("approval_required") or []
    }
    gaps = [f"{tool} is not listed for approval" for tool in sorted(named - listed)]
    directive = document.get("instructions", {}).get("core_directive", "")
    if named and "approval" not in directive.lower():
        gaps.append("the directive does not say approval is needed")
    return gaps


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R018
def test_every_gated_tool_carries_its_declaration():
    tools = _served()
    missing = [t for t in DECLARED_GATED if t not in tools]
    assert missing == [], missing
    assert set(DECLARED_GATED) <= _destructive(tools)


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R018
def test_every_prompt_waits_for_approval_on_the_destructive_tools_it_names():
    destructive = _destructive(_served())
    for name, document in _documents().items():
        assert approval_gaps(document, destructive) == [], name


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R018
def test_every_prompt_states_what_it_changes_and_what_waits():
    for name, document in _documents().items():
        directive = document["instructions"]["core_directive"]
        assert MARK in directive, name


# spec: CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R018
def test_a_prompt_that_drops_the_approval_is_refused():
    destructive = sorted(_destructive(_served()))
    assert destructive, "the connector declares no destructive tool"
    tool = destructive[0]
    bare = {
        "instructions": {"core_directive": f"Call {tool} now."},
        "agent": {"tools": [tool], "guardrails": {"approval_required": []}},
    }
    assert approval_gaps(bare, {tool}) == [
        f"{tool} is not listed for approval",
        "the directive does not say approval is needed",
    ]
    covered = {
        "instructions": {"core_directive": f"Call {tool} only after approval."},
        "agent": {
            "tools": [tool],
            "guardrails": {"approval_required": [f"call {tool}"]},
        },
    }
    assert approval_gaps(covered, {tool}) == []
