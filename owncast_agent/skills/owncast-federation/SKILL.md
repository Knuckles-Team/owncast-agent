---
name: owncast-federation
skill_type: skill
description: >-
  Manage Owncast fediverse federation: followers, follow requests, federated messages and
  federation settings. Do NOT use for tasks outside the owncast-agent connector.
license: MIT
tags: [owncast, mcp]
metadata:
  author: Knuckles-Team
  version: '1.0.0'
---

# Owncast fediverse federation

Use the typed tools of the `owncast-agent` connector: one tool per upstream API operation, named `owncast_<operation>`. Each tool takes typed parameters; there is no `action` or `params_json` routing.

## Where the data lives

- **owncast-stream** (`OWNCAST_URL`): holds Stream; read with `owncast_get_status`.
- **owncast-viewers** (`OWNCAST_URL`): holds Viewer; read with `owncast_get_active_viewers`.
- **owncast-hardware** (`OWNCAST_URL`): holds HardwareSample; read with `owncast_get_hardware_stats`.
- **owncast-chat** (`OWNCAST_URL`): holds ChatMessage; read with `owncast_get_chat_messages_admin`.
- **owncast-followers** (`OWNCAST_URL`): holds Person; read with `owncast_get_followers`.

## Workflows (tool-use contracts)

Each workflow is a tool-use contract in the connector ontology. Run the steps in order; read before you write.

### `owncast-manage-follower`

1. `owncast_get_blocked_and_rejected_followers` (no parameters) - Get blocked and rejected followers.
2. `owncast_get_followers` (`limit`, `offset`) - Get followers.
3. `owncast_get_followers_admin` (`limit`, `offset`) - Get followers admin.
4. `owncast_get_pending_follow_requests` (no parameters) - Get pending follow requests.
5. `owncast_approve_follower` (`confirm`, `actor_iri`, `approved`) - Run approve follower. (destructive: ask the operator first)
6. `owncast_remote_follow` (`confirm`, `account`) - Run remote follow. (destructive: ask the operator first)

### `owncast-inspect-federated-message`

1. `owncast_get_federated_actions` (`limit`, `offset`) - Get federated actions.

### `owncast-manage-fediverse-auth`

1. `owncast_register_fediverse_otprequest` (`confirm`, `access_token`, `account`) - Register fediverse otprequest. (destructive: ask the operator first)
2. `owncast_verify_fediverse_otprequest` (`confirm`, `code`) - Verify fediverse otprequest. (destructive: ask the operator first)

### `owncast-manage-federation-settings`

1. `owncast_set_federation_activity_private` (`confirm`, `body`) - Set federation activity private. (destructive: ask the operator first)
2. `owncast_set_federation_block_domains` (`confirm`, `body`) - Set federation block domains. (destructive: ask the operator first)
3. `owncast_set_federation_enabled` (`confirm`, `body`) - Set federation enabled. (destructive: ask the operator first)
4. `owncast_set_federation_go_live_message` (`confirm`, `body`) - Set federation go live message. (destructive: ask the operator first)
5. `owncast_set_federation_show_engagement` (`confirm`, `body`) - Set federation show engagement. (destructive: ask the operator first)
6. `owncast_set_federation_username` (`confirm`, `body`) - Set federation username. (destructive: ask the operator first)

## Guardrails

- Never print or log the admin token, stream keys or webhook secrets.
- Read before you write: every change starts from the read steps of its contract.
- Confirm the stream is online before acting on live-only signals.
- Report a tool refusal or HTTP error as it is; never retry past a refusal or invent a result.

## Steps

1. Read the current state with `owncast_get_pending_follow_requests` and verify each pending request shows an actor IRI.
2. Name the exact change to the person and verify explicit approval for `owncast_approve_follower` when it is an approval or a federation setting change.
3. Apply the change with `owncast_approve_follower` and verify the response reports success for the actor IRI.
4. Read the state back with `owncast_get_followers_admin` and verify the actor is listed with the new approval state.

## Failure recovery

| Failure | Cause | Recovery |
|---|---|---|
| 401 or 403 response | `OWNCAST_TOKEN` is missing or lacks admin scope, or `OWNCAST_URL` points at the wrong instance | Set `OWNCAST_URL` and an admin `OWNCAST_TOKEN` in the environment, restart the server, and repeat the first read call |
| Follower not listed | The actor IRI is mistyped or the request was already handled | Reread `owncast_get_blocked_and_rejected_followers` and `owncast_get_pending_follow_requests` and use the IRI returned |
| Federation setting change has no effect | Federation is disabled on the server | Call `owncast_set_federation_enabled` after approval, then repeat the setting call |
