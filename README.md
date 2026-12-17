# Owncast

[Pages](https://knuckles-team.github.io/owncast-agent/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=owncast-agent) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/owncast-agent)](https://pypi.org/project/owncast-agent/) [![License](https://img.shields.io/pypi/l/owncast-agent)](LICENSE) [![CI](https://github.com/Knuckles-Team/owncast-agent/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/owncast-agent/actions/workflows/connector.yml)

Run an Owncast live-streaming server: see who is watching, moderate chat, and change the stream, appearance, federation and notification settings.

## What you can ask

- Is my stream live, and how many people are watching right now?
- Hide the last chat message and ban the IP address that sent it.
- Change the stream title to Friday build night and update the welcome message.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Owncast tools")`. Arbora serves this connector as the fleet server `owncast-agent`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `owncast-agent`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install owncast-agent
OWNCAST_URL=https://stream.example.com OWNCAST_TOKEN=your-access-token owncast-agent --transport stdio
```

## Example

Returns whether the stream is online, the viewer count and the stream title; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "owncast-agent",
        "tool": "owncast_get_status",
        "arguments": {},
    },
)
```

## Tools by purpose

124 tools; 38 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Stream status and viewers | See whether the stream is live, who is watching now and over time, past broadcasts and the broadcaster. | `owncast_disconnect_inbound_connection` |
| Server health and logs | Read hardware statistics, video playback metrics, logs and warnings, and use the Prometheus endpoint. | `owncast_delete_prometheus_api`, `owncast_post_prometheus_api`, `owncast_put_prometheus_api`, `owncast_report_playback_metrics` |
| Stream title and video | Change the stream title and the video settings: stream keys, latency, output variants, codec, ffmpeg path, RTMP port, storage and serving endpoint. | `owncast_external_set_stream_title`, `owncast_set_ffmpeg_path`, `owncast_set_rtmpserver_port`, `owncast_set_s3_configuration`, `owncast_set_stream_keys`, `owncast_set_stream_latency_level`, `owncast_set_stream_output_variants`, `owncast_set_stream_title`, `owncast_set_video_codec`, `owncast_set_video_serving_endpoint` |
| Site identity and appearance | Read the server configuration and change the name, summary, welcome message, logo, favicon, styles, tags, social links and other page content. | `owncast_reset_favicon`, `owncast_set_custom_color_variable_values`, `owncast_set_custom_javascript`, `owncast_set_custom_offline_message`, `owncast_set_custom_styles`, `owncast_set_external_actions`, `owncast_set_extra_page_content`, `owncast_set_favicon`, `owncast_set_hide_viewer_count`, `owncast_set_logo`, `owncast_set_nsfw`, `owncast_set_server_name`, `owncast_set_server_summary`, `owncast_set_server_url`, `owncast_set_server_welcome_message`, `owncast_set_social_handles`, `owncast_set_tags` |
| Network and admin access | Change the web server address and port, the websocket host and the admin password, and control directory listing and search indexing. | `owncast_reset_ypregistration`, `owncast_set_admin_password`, `owncast_set_directory_enabled`, `owncast_set_disable_search_indexing`, `owncast_set_socket_host_override`, `owncast_set_web_server_ip`, `owncast_set_web_server_port` |
| Chat messages | Read chat history and send chat, system and bot messages, and hide or show messages. | `owncast_external_update_message_visibility`, `owncast_send_chat_action`, `owncast_send_federated_message`, `owncast_send_integration_chat_message`, `owncast_send_system_message`, `owncast_send_system_message_to_connected_client`, `owncast_send_user_message`, `owncast_update_message_visibility`, `owncast_update_message_visibility_admin` |
| Chat users and moderation | See connected chat users, enable or disable users, name moderators, ban IP addresses and set chat rules such as spam protection and username lists. | `owncast_ban_ipaddress`, `owncast_register_anonymous_chat_user`, `owncast_set_chat_disabled`, `owncast_set_chat_join_messages_enabled`, `owncast_set_chat_require_authentication`, `owncast_set_chat_slur_filter_enabled`, `owncast_set_chat_spam_protection_enabled`, `owncast_set_enable_established_chat_user_mode`, `owncast_set_forbidden_username_list`, `owncast_set_suggested_username_list`, `owncast_unban_ipaddress`, `owncast_update_user_enabled`, `owncast_update_user_enabled_admin`, `owncast_update_user_moderator` |
| Custom emoji | List, upload and delete the custom emoji of the chat. | `owncast_delete_custom_emoji`, `owncast_upload_custom_emoji` |
| Fediverse | Manage followers and follow requests, post to the fediverse and change the federation settings. | `owncast_approve_follower`, `owncast_register_fediverse_otprequest`, `owncast_remote_follow`, `owncast_set_federation_activity_private`, `owncast_set_federation_block_domains`, `owncast_set_federation_enabled`, `owncast_set_federation_go_live_message`, `owncast_set_federation_show_engagement`, `owncast_set_federation_username`, `owncast_verify_fediverse_otprequest` |
| Sign-in with IndieAuth | Run the steps of an IndieAuth sign-in for chat users. | `owncast_handle_indie_auth_endpoint_post`, `owncast_start_indie_auth_flow` |
| Notifications | Set up browser and Discord notifications for going live and register a viewer for them. | `owncast_register_for_live_notifications`, `owncast_set_browser_notification_configuration`, `owncast_set_discord_notification_configuration` |
| Webhooks and API access | List, create and delete webhooks and access tokens for external applications. | `owncast_create_external_apiuser`, `owncast_create_webhook`, `owncast_delete_external_apiuser`, `owncast_delete_webhook` |
| Server updates | See which auto-update options exist, start an update and restart the server. | `owncast_auto_update_force_quit`, `owncast_auto_update_start` |
| Knowledge graph | Load live Owncast telemetry into the knowledge graph as typed nodes. | `owncast_ingest_telemetry` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `OWNCAST_URL` | yes | The address of your Owncast server. |
| `OWNCAST_TOKEN` | yes | An admin or integration access token, created in the Owncast admin. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
