---
name: owncast-chat-administration
skill_type: skill
description: >-
  Moderate and administer Owncast chat: messages, users, moderators, IP bans, emoji,
  system messages and chat settings. Do NOT use for tasks outside the owncast-agent
  connector.
license: MIT
tags: [owncast, mcp]
metadata:
  author: Knuckles-Team
  version: '1.0.0'
---

# Owncast chat administration

Use the typed tools of the `owncast-agent` connector: one tool per upstream API operation, named `owncast_<operation>`. Each tool takes typed parameters; there is no `action` or `params_json` routing.

## Where the data lives

- **owncast-stream** (`OWNCAST_URL`): holds Stream; read with `owncast_get_status`.
- **owncast-viewers** (`OWNCAST_URL`): holds Viewer; read with `owncast_get_active_viewers`.
- **owncast-hardware** (`OWNCAST_URL`): holds HardwareSample; read with `owncast_get_hardware_stats`.
- **owncast-chat** (`OWNCAST_URL`): holds ChatMessage; read with `owncast_get_chat_messages_admin`.
- **owncast-followers** (`OWNCAST_URL`): holds Person; read with `owncast_get_followers`.

## Workflows (tool-use contracts)

Each workflow is a tool-use contract in the connector ontology. Run the steps in order; read before you write.

### `owncast-manage-ban`

1. `owncast_get_ipaddress_bans` (no parameters) - Get ipaddress bans.
2. `owncast_ban_ipaddress` (`confirm`, `body`) - Run ban ipaddress. (destructive: ask the operator first)
3. `owncast_unban_ipaddress` (`confirm`, `body`) - Run unban ipaddress. (destructive: ask the operator first)

### `owncast-manage-emoji`

1. `owncast_get_custom_emoji_list` (no parameters) - Get custom emoji list.
2. `owncast_upload_custom_emoji` (`confirm`, `data`, `name`) - Upload custom emoji. (destructive: ask the operator first)
3. `owncast_delete_custom_emoji` (`confirm`, `name`) - Delete custom emoji. (destructive: ask the operator first)

### `owncast-manage-message`

1. `owncast_external_get_chat_messages` (no parameters) - Run external get chat messages.
2. `owncast_get_chat_messages` (`access_token`) - Get chat messages.
3. `owncast_get_chat_messages_admin` (no parameters) - Get chat messages admin.
4. `owncast_send_chat_action` (`confirm`, `body`) - Send chat action. (destructive: ask the operator first)
5. `owncast_send_federated_message` (`confirm`, `body`) - Send federated message. (destructive: ask the operator first)
6. `owncast_send_integration_chat_message` (`confirm`, `body`) - Send integration chat message. (destructive: ask the operator first)
7. `owncast_send_system_message` (`confirm`, `body`) - Send system message. (destructive: ask the operator first)
8. `owncast_send_system_message_to_connected_client` (`confirm`, `body`, `client_id`) - Send system message to connected client. (destructive: ask the operator first)
9. `owncast_send_user_message` (`confirm`) - Send user message. (destructive: ask the operator first)
10. `owncast_external_update_message_visibility` (`confirm`, `body`) - Run external update message visibility. (destructive: ask the operator first)
11. `owncast_update_message_visibility` (`confirm`, `access_token`, `body`) - Update message visibility. (destructive: ask the operator first)
12. `owncast_update_message_visibility_admin` (`confirm`, `body`) - Update message visibility admin. (destructive: ask the operator first)

### `owncast-manage-user`

1. `owncast_external_get_connected_chat_clients` (no parameters) - Run external get connected chat clients.
2. `owncast_external_get_user_details` (`user_id`) - Run external get user details.
3. `owncast_get_connected_chat_clients` (no parameters) - Get connected chat clients.
4. `owncast_get_disabled_users` (no parameters) - Get disabled users.
5. `owncast_get_moderators` (no parameters) - Get moderators.
6. `owncast_get_user_details` (`access_token`, `user_id`) - Get user details.
7. `owncast_register_anonymous_chat_user` (`confirm`, `display_name`, `x_forwarded_user`) - Register anonymous chat user. (destructive: ask the operator first)
8. `owncast_set_enable_established_chat_user_mode` (`confirm`, `body`) - Set enable established chat user mode. (destructive: ask the operator first)
9. `owncast_set_forbidden_username_list` (`confirm`, `value`) - Set forbidden username list. (destructive: ask the operator first)
10. `owncast_set_suggested_username_list` (`confirm`, `value`) - Set suggested username list. (destructive: ask the operator first)
11. `owncast_update_user_enabled` (`confirm`, `access_token`, `enabled`, `user_id`) - Update user enabled. (destructive: ask the operator first)
12. `owncast_update_user_enabled_admin` (`confirm`, `enabled`, `user_id`) - Update user enabled admin. (destructive: ask the operator first)
13. `owncast_update_user_moderator` (`confirm`, `is_moderator`, `user_id`) - Update user moderator. (destructive: ask the operator first)

### `owncast-manage-notification`

1. `owncast_register_for_live_notifications` (`confirm`, `access_token`, `channel`, `destination`) - Register for live notifications. (destructive: ask the operator first)

### `owncast-manage-chat-settings`

1. `owncast_set_chat_disabled` (`confirm`, `body`) - Set chat disabled. (destructive: ask the operator first)
2. `owncast_set_chat_join_messages_enabled` (`confirm`, `body`) - Set chat join messages enabled. (destructive: ask the operator first)
3. `owncast_set_chat_require_authentication` (`confirm`, `body`) - Set chat require authentication. (destructive: ask the operator first)
4. `owncast_set_chat_slur_filter_enabled` (`confirm`, `body`) - Set chat slur filter enabled. (destructive: ask the operator first)
5. `owncast_set_chat_spam_protection_enabled` (`confirm`, `body`) - Set chat spam protection enabled. (destructive: ask the operator first)

## Guardrails

- Never print or log the admin token, stream keys or webhook secrets.
- Read before you write: every change starts from the read steps of its contract.
- Confirm the stream is online before acting on live-only signals.
- Report a tool refusal or HTTP error as it is; never retry past a refusal or invent a result.

## Steps

1. Read the current state with `owncast_get_chat_messages_admin` and verify the response lists messages with ids.
2. Name the exact change to the person and verify explicit approval for `owncast_update_message_visibility_admin` when it is a ban, a user disable or an emoji delete.
3. Apply the change with `owncast_update_message_visibility_admin` and verify the response reports success for the message id.
4. Read the state back with `owncast_get_chat_messages_admin` and verify the message shows its new visibility.

## Failure recovery

| Failure | Cause | Recovery |
|---|---|---|
| 401 or 403 response | `OWNCAST_TOKEN` is missing or lacks admin scope, or `OWNCAST_URL` points at the wrong instance | Set `OWNCAST_URL` and an admin `OWNCAST_TOKEN` in the environment, restart the server, and repeat the first read call |
| Destructive call refused | `confirm=true` was not passed to `owncast_delete_custom_emoji` | Ask the operator first, then repeat the call with `confirm=true` |
| Unknown user or message id | The id came from memory | Reread with `owncast_get_chat_messages_admin` or `owncast_get_disabled_users` and use the id returned |
