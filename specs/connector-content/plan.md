# CONN-OWNCAST-AGENT-CONNECTOR-CONTENT — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

This plan states how `owncast-agent` delivers the rows of `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT`. The live caller is the `owncast-mcp` console script. The owner is the `owncast_agent` package. The rows reuse the `scion-sdk` helpers and add no second authority. The plan changes no runtime code.

## Technical Context

- **Language/Version**: Python >=3.12, <3.15
- **Primary Dependencies**: scion-sdk[mcp]>=0.6.4,<0.7.0; fastmcp; further pins in `pyproject.toml` (scion-sdk[mcp]>=0.6.4,<0.7.0, requests>=2.34.2)
- **Storage**: N/A, the connector keeps no store of its own
- **Testing**: pytest; each row names the proving test as `path::name`
- **Target Platform**: Linux container and stdio or streamable HTTP MCP clients
- **Project Type**: connector
- **Performance Goals**: N/A, the vendor service sets the latency
- **Constraints**: vendor calls go through the SDK governed client; no connector-local transport
- **Scale/Scope**: 1 active row(s) in this spec

## Constitution Check

- Organization constitution 1.5.0, spec-first change: pass. Every behaviour is a row of this spec with a bound or planned test.
- Repository article R-I, connector scope: pass. The rows stay inside this connector's one external system and reuse the SDK for shared capabilities.

## Project Structure

- `pyproject.toml` (existing)
- `owncast_agent/__init__.py` (existing)
- `tests/test_default_content_surfaces.py` (existing)

## Phase 0: Research

No unknowns. Every row names its code and test; the caller chain of each row was read from the code.

## Phase 1: Design

### Summary

This plan states how `owncast-agent` delivers the rows of `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT`. The live caller is the `owncast-mcp` console script. The owner is the `owncast_agent` package. The rows reuse the `scion-sdk` helpers and add no second authority. The plan changes no runtime code.

### Technical Context

- **Language/Version**: Python >=3.12, <3.15
- **Primary Dependencies**: scion-sdk[mcp]>=0.6.4,<0.7.0; fastmcp; further pins in `pyproject.toml` (scion-sdk[mcp]>=0.6.4,<0.7.0, requests>=2.34.2)
- **Storage**: N/A, the connector keeps no store of its own
- **Testing**: pytest; each row names the proving test as `path::name`
- **Target Platform**: Linux container and stdio or streamable HTTP MCP clients
- **Project Type**: connector
- **Performance Goals**: N/A, the vendor service sets the latency
- **Constraints**: vendor calls go through the SDK governed client; no connector-local transport
- **Scale/Scope**: 1 active row(s) in this spec

### Constitution Check

- Organization constitution 1.5.0, spec-first change: pass. Every behaviour is a row of this spec with a bound or planned test.
- Repository article R-I, connector scope: pass. The rows stay inside this connector's one external system and reuse the SDK for shared capabilities.

### Project Structure

- `pyproject.toml` (existing)
- `owncast_agent/__init__.py` (existing)
- `tests/test_default_content_surfaces.py` (existing)

### Phase 0: Research

No unknowns. Every row names its code and test; the caller chain of each row was read from the code.

### Phase 1: Design

### Summary

This plan states how `owncast-agent` delivers the rows of `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT`. The live caller is the `owncast-mcp` console script. The owner is the `owncast_agent` package. The rows reuse the `scion-sdk` helpers and add no second authority. The plan changes no runtime code.

### Technical Context

- **Language/Version**: Python >=3.12, <3.15
- **Primary Dependencies**: scion-sdk[mcp]>=0.6.4,<0.7.0; fastmcp; further pins in `pyproject.toml` (scion-sdk[mcp]>=0.6.4,<0.7.0, requests>=2.34.2)
- **Storage**: N/A, the connector keeps no store of its own
- **Testing**: pytest; each row names the proving test as `path::name`
- **Target Platform**: Linux container and stdio or streamable HTTP MCP clients
- **Project Type**: connector
- **Performance Goals**: N/A, the vendor service sets the latency
- **Constraints**: vendor calls go through the SDK governed client; no connector-local transport
- **Scale/Scope**: 1 active row(s) in this spec

### Constitution Check

- Organization constitution 1.5.0, spec-first change: pass. Every behaviour is a row of this spec with a bound or planned test.
- Repository article R-I, connector scope: pass. The rows stay inside this connector's one external system and reuse the SDK for shared capabilities.

### Project Structure

- `pyproject.toml` (existing)
- `owncast_agent/__init__.py` (existing)
- `tests/test_default_content_surfaces.py` (existing)

### Phase 0: Research

No unknowns. Every row names its code and test; the caller chain of each row was read from the code.

### Phase 1: Design

### Architecture

`pyproject.toml` declares `owncast-mcp` as the connector identity. `create_mcp_server` resolves the packaged content of `owncast_agent` from it.

### Phase 2: Task approach

`tasks.md` holds one task per row, producer first. Rows that depend on none run in parallel. A task is checked when its `Spec:` trailer is on the default branch.

### Complexity Tracking

None. The constitution check passed.

### Build contract

- `pre-commit run --all-files` runs ruff check, ruff format, the shared `connector-standard`, `spec`, `secrets` and `dependency-readiness` gates at the pinned shared revision.
- `uv run pytest tests` runs the proving tests; the shared complexity, duplication and KISS gates apply their org thresholds and this repository sets no local override.
- A change adds no scanner suppression and no duplicate implementation of an SDK helper.

### Production caller chain

- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R001`: `owncast-mcp` in `pyproject.toml` runs `owncast_agent.mcp_server:mcp_server`, which builds the server from the `scion_sdk.connector` entry point `owncast_agent:connector` (`owncast_agent/__init__.py:106`); the SDK `Connector` then lists the packaged skills, ontology and prompts.

### Cross-repo seams

None. The rows depend only on the published `scion-sdk` package, which the connector imports.

### Phase 2: Task approach

`tasks.md` holds one task per row, producer first. Rows that depend on none run in parallel. A task is checked when its `Spec:` trailer is on the default branch.

### Complexity Tracking

None. The constitution check passed.

### Build contract

- `pre-commit run --all-files` runs ruff check, ruff format, the shared `connector-standard`, `spec`, `secrets` and `dependency-readiness` gates at the pinned shared revision.
- `uv run pytest tests` runs the proving tests; the shared complexity, duplication and KISS gates apply their org thresholds and this repository sets no local override.
- A change adds no scanner suppression and no duplicate implementation of an SDK helper.

### Production caller chain

- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R001`: `owncast-mcp` in `pyproject.toml` runs `owncast_agent.mcp_server:mcp_server`, which builds the server from the `scion_sdk.connector` entry point `owncast_agent:connector` (`owncast_agent/__init__.py:106`); the SDK `Connector` then lists the packaged skills, ontology and prompts.

### Cross-repo seams

None. The rows depend only on the published `scion-sdk` package, which the connector imports.

## Phase 2: Task approach

`tasks.md` holds one task per row, producer first. Rows that depend on none run in parallel. A task is checked when its `Spec:` trailer is on the default branch.

## Complexity Tracking

None. The constitution check passed.

## Build contract

- `pre-commit run --all-files` runs ruff check, ruff format, the shared `connector-standard`, `spec`, `secrets` and `dependency-readiness` gates at the pinned shared revision.
- `uv run pytest tests` runs the proving tests; the shared complexity, duplication and KISS gates apply their org thresholds and this repository sets no local override.
- A change adds no scanner suppression and no duplicate implementation of an SDK helper.

## Production caller chain

- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R001`: `owncast-mcp` in `pyproject.toml` runs `owncast_agent.mcp_server:mcp_server`, which builds the server from the `scion_sdk.connector` entry point `owncast_agent:connector` (`owncast_agent/__init__.py:106`); the SDK `Connector` then lists the packaged skills, ontology and prompts.
- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007`: MCP `prompts/list` -> `owncast_agent/prompts/owncast-chat-moderator.json` served by the SDK from the package.
- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R008`: MCP `prompts/list` -> `owncast_agent/prompts/owncast-community-manager.json` served by the SDK from the package.
- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R009`: MCP `prompts/list` -> `owncast_agent/prompts/owncast-site-administrator.json` served by the SDK from the package.
- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R010`: MCP `prompts/list` -> `owncast_agent/prompts/owncast-stream-operator.json` served by the SDK from the package.
- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R011`: MCP `prompts/list` -> `owncast_agent/prompts/streaming_specialist.json` served by the SDK from the package.
- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R012`: MCP `prompts/list` reaches the prompts under `owncast_agent/prompts/`; the destructive declaration of each served tool is what the caller's approval rules read before a call.

## Cross-repo seams

None. The rows depend only on the published `scion-sdk` package, which the connector imports.
