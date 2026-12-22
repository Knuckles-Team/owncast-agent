# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [3.0.0] - 2026-12-22

This version needs Owncast 0.3.0 or later for the favicon, for disconnecting the stream and for resetting the directory registration.

### Changed
- Every tool that changes something on the server is now served destructive and refuses a call without `confirm`. Before, most of them ran at once (CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R023).
- `owncast_get_server_config` serves named fields only. For each secret of the server it says only whether it is set (`adminPasswordSet`, `streamKeyCount`, `credentialsSet`, `webhookSet`). `owncast_get_web_config` serves named fields only too (CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R024).
- Every prompt names the tools that wait for approval (CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R018).

### Fixed
- `owncast_set_favicon` sent no image. It now requires `favicon`, a PNG or ICO data URI, and refuses with `SERVER_TOO_OLD` on a server before 0.3.0 (CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R022).
- `owncast_handle_indie_auth_endpoint_post` sent an empty form. It now requires `code`, `redirect_uri`, `client_id` and `code_verifier` (CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R022).
- `owncast_disconnect_inbound_connection` and `owncast_reset_ypregistration` send `POST`. They sent `GET`, which Owncast 0.3.0 refuses (CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R023).

### Removed
- `owncast_auto_update_options`, `owncast_auto_update_start` and `owncast_auto_update_force_quit`, with the workflow `owncast-manage-maintenance`. This connector supports the current Owncast server, which has no self-update (CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R023).
- `owncast_post_prometheus_api`, `owncast_put_prometheus_api` and `owncast_delete_prometheus_api`. The server answers every method on that address with the same metrics page and changes nothing. Use `owncast_get_prometheus_api` (CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R021).

## [2.3.12] - 2026-12-03

### Added
- `owncast_get_stream_history`: each past broadcast with its start, end and peak viewers. Sessions are folded from observed `/status` payloads into a JSON file (`OWNCAST_SESSION_FILE`, default under the state directory) (CONN-OWNCAST-AGENT-COMPETENCY-OPERATIONS-R001).

## [2.3.11] - 2026-12-03

### Changed
- Require scion-sdk 0.14.1. The server starts under the SDK's served-security profile and its owner-approval check.

## [2.3.8] - 2026-11-06

### Fixed
- Publish the container image and Python connector again: the pipeline no longer sets `container-enabled: false` and `python-connector: false`, which had skipped `publish-docker` since 2.3.4.
- Remove the unreachable action-routed registrars; skills, prompt and source mapping name the typed `owncast_*` tools.

## [2.3.7] - 2026-10-30

### Changed
- Require `scion-sdk>=0.6.4,<0.7.0`; `uv.lock` relocked.

## [2.3.3] - 2026-10-23

### Changed
- Requires `agent-connector-sdk>=0.4.1`; data sources are declared in code (`connector_sources`).

## [Unreleased]

### Added
- Packaged `owncast-agent-development` skill with the repository's rapid-delivery contract.
- Action-Routed dynamic metaprogramming to drastically reduce tool limits while preserving 1:1 endpoint parity
- Pytest concept markers (`@pytest.mark.concept`) and docstring traceability mapping to the master concepts registry
- Full Environment Variables documentation section in README.md detailing 15 configuration settings

### Changed
- Replaced 122 independent tools with 4 tag-grouped dynamic routers
- Standardized tool schemas and removed any underscored parameters
- Refactored action routing in `mcp_server.py` to use dynamic method lookups based on strict sets of allowed actions, reducing module size by 64% and simplifying complexity
- Restructured `tests/` directory into cleanly isolated `tests/unit/` and `tests/integration/` suites
- Combined duplicate test client fixtures into a shared, reusable `tests/conftest.py`

### Fixed
- Pydantic V2 validations and Pytest failures related to missing parameters or schema conflicts
- Unused coroutine warning by correctly awaiting FastMCP's async `Context.info` calls
- Zero-assertion test cases by adding robust verification assertions to brute force API and reload scenarios

## [0.14.0] - 2026-04-29

### Added
- Initial release
