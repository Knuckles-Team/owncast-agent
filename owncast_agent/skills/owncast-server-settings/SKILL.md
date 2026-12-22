---
name: owncast-server-settings
skill_type: skill
description: >-
  Read and change Owncast server settings: identity, appearance, video, networking,
  storage and notifications. Do NOT use for tasks outside the owncast-agent connector.
license: MIT
tags: [owncast, mcp]
metadata:
  author: Knuckles-Team
  version: '1.0.0'
---

# Owncast server settings

Use the typed tools of the `owncast-agent` connector: one tool per upstream API operation, named `owncast_<operation>`. Each tool takes typed parameters; there is no `action` or `params_json` routing.

## Where the data lives

- **owncast-stream** (`OWNCAST_URL`): holds Stream; read with `owncast_get_status`.
- **owncast-viewers** (`OWNCAST_URL`): holds Viewer; read with `owncast_get_active_viewers`.
- **owncast-hardware** (`OWNCAST_URL`): holds HardwareSample; read with `owncast_get_hardware_stats`.
- **owncast-chat** (`OWNCAST_URL`): holds ChatMessage; read with `owncast_get_chat_messages_admin`.
- **owncast-followers** (`OWNCAST_URL`): holds Person; read with `owncast_get_followers`.

## Workflows (tool-use contracts)

Each workflow is a tool-use contract in the connector ontology. Run the steps in order; read before you write.

### `owncast-inspect-config`

1. `owncast_get_all_social_platforms` (no parameters) - Get all social platforms.
2. `owncast_get_server_config` (no parameters) - Get server config.
3. `owncast_get_web_config` (no parameters) - Get web config.

### `owncast-manage-appearance`

1. `owncast_set_custom_color_variable_values` (`confirm`, `value`) - Set custom color variable values. (destructive: ask the operator first)
2. `owncast_set_custom_javascript` (`confirm`, `body`) - Set custom javascript. (destructive: ask the operator first)
3. `owncast_set_custom_offline_message` (`confirm`, `body`) - Set custom offline message. (destructive: ask the operator first)
4. `owncast_set_custom_styles` (`confirm`, `body`) - Set custom styles. (destructive: ask the operator first)
5. `owncast_set_external_actions` (`confirm`, `value`) - Set external actions. (destructive: ask the operator first)
6. `owncast_set_extra_page_content` (`confirm`, `body`) - Set extra page content. (destructive: ask the operator first)
7. `owncast_set_favicon` (`confirm`, `favicon`) - Set the favicon from a PNG or ICO data URI. (destructive: ask the operator first)
8. `owncast_set_logo` (`confirm`, `body`) - Set logo. (destructive: ask the operator first)
9. `owncast_reset_favicon` (`confirm`) - Reset favicon. (destructive: ask the operator first)

### `owncast-manage-identity`

1. `owncast_set_admin_password` (`confirm`, `body`) - Set admin password. (destructive: ask the operator first)
2. `owncast_set_directory_enabled` (`confirm`, `body`) - Set directory enabled. (destructive: ask the operator first)
3. `owncast_set_disable_search_indexing` (`confirm`, `body`) - Set disable search indexing. (destructive: ask the operator first)
4. `owncast_set_hide_viewer_count` (`confirm`, `body`) - Set hide viewer count. (destructive: ask the operator first)
5. `owncast_set_nsfw` (`confirm`, `body`) - Set nsfw. (destructive: ask the operator first)
6. `owncast_set_server_name` (`confirm`, `body`) - Set server name. (destructive: ask the operator first)
7. `owncast_set_server_summary` (`confirm`, `body`) - Set server summary. (destructive: ask the operator first)
8. `owncast_set_server_url` (`confirm`, `body`) - Set server url. (destructive: ask the operator first)
9. `owncast_set_server_welcome_message` (`confirm`, `body`) - Set server welcome message. (destructive: ask the operator first)
10. `owncast_set_social_handles` (`confirm`, `value`) - Set social handles. (destructive: ask the operator first)

### `owncast-manage-notifications`

1. `owncast_set_browser_notification_configuration` (`confirm`, `value`) - Set browser notification configuration. (destructive: ask the operator first)
2. `owncast_set_discord_notification_configuration` (`confirm`, `value`) - Set discord notification configuration. (destructive: ask the operator first)

### `owncast-manage-video`

1. `owncast_set_ffmpeg_path` (`confirm`, `body`) - Set ffmpeg path. (destructive: ask the operator first)
2. `owncast_set_rtmpserver_port` (`confirm`, `body`) - Set rtmpserver port. (destructive: ask the operator first)
3. `owncast_set_s3_configuration` (`confirm`, `value`) - Set s3 configuration. (destructive: ask the operator first)
4. `owncast_set_socket_host_override` (`confirm`, `body`) - Set socket host override. (destructive: ask the operator first)
5. `owncast_set_stream_keys` (`confirm`, `value`) - Set stream keys. (destructive: ask the operator first)
6. `owncast_set_stream_latency_level` (`confirm`, `body`) - Set stream latency level. (destructive: ask the operator first)
7. `owncast_set_tags` (`confirm`, `body`) - Set tags. (destructive: ask the operator first)
8. `owncast_set_video_codec` (`confirm`, `body`) - Set video codec. (destructive: ask the operator first)
9. `owncast_set_video_serving_endpoint` (`confirm`, `body`) - Set video serving endpoint. (destructive: ask the operator first)
10. `owncast_set_web_server_ip` (`confirm`, `body`) - Set web server ip. (destructive: ask the operator first)
11. `owncast_set_web_server_port` (`confirm`, `body`) - Set web server port. (destructive: ask the operator first)

## Guardrails

- Never print or log the admin token, stream keys or webhook secrets.
- Read before you write: every change starts from the read steps of its contract.
- Confirm the stream is online before acting on live-only signals.
- Report a tool refusal or HTTP error as it is; never retry past a refusal or invent a result.

## Steps

1. Read the current state with `owncast_get_server_config` and verify the response lists the current settings.
2. Name the exact change to the person and verify explicit approval for `owncast_set_server_name` when it is an admin password change, a stream key change or a favicon reset.
3. Apply the change with `owncast_set_server_name` and verify the response reports success.
4. Read the state back with `owncast_get_server_config` and verify the changed setting holds the new value.

## Failure recovery

| Failure | Cause | Recovery |
|---|---|---|
| 401 or 403 response | `OWNCAST_TOKEN` is missing or lacks admin scope, or `OWNCAST_URL` points at the wrong instance | Set `OWNCAST_URL` and an admin `OWNCAST_TOKEN` in the environment, restart the server, and repeat the first read call |
| Setting not applied | A restart-only setting such as a port was changed | Read `owncast_get_server_config` to confirm the stored value and ask the operator to restart the server |
| Reset refused | `confirm=true` was not passed to `owncast_reset_favicon` | Ask the operator first, then repeat with `confirm=true` |
