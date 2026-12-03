# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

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
