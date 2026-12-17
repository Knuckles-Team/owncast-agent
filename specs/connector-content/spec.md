# CONN-OWNCAST-AGENT-CONNECTOR-CONTENT — The connector serves its packaged content

Owner: owncast-agent. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `owncast-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Delivery mapping

Component: owncast-agent connector
Part: conn.media.owncast-agent — owncast-agent

Code: ../../owncast_agent/__init__.py

## Why a new spec

Searched `specs/` of `owncast-agent` with `git grep` for the terms of this spec. No other spec of this repository owns the capability, so this spec owns it.

## User Scenarios & Testing

### User Story 1 - Default content (Priority: P1)

The fleet operator and the engine rely on this behaviour of `owncast-agent`: `pyproject.toml` declares `owncast-mcp` as the single `scion_sdk.connector` entry point. It is proven independently of the other stories.

**Acceptance Scenarios**:

1. **Given** the `owncast-agent` connector built from the default branch, **When** `tests/test_default_content_surfaces.py::test_default_content_surfaces` runs, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.
2. **Given** the connector is configured, **When** the behaviour of row `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R003` (pack extends only the core ontology) is exercised, **Then** no core class or property is redeclared and no retired IRI base remains. Test: `tests/test_pack_extends_core.py::test_pack_declares_no_core_term`.

### Edge Cases

- The vendor service is unreachable or rejects the credential: the connector returns the SDK typed error and never a partial result.
- An argument outside the documented inputs is refused with the SDK typed refusal and causes no effect on the vendor service.
- If `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R003` is not met, its proving test fails: pack extends only the core ontology.

## Requirements

- **FR-001**: Default content. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R001`.
- **FR-002**: Pack extends only the core ontology. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R003`.
- **FR-003**: Chat moderator agent. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007`.
- **FR-004**: Community manager agent. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R008`.
- **FR-005**: Site administrator agent: maintain the server configuration, integrations and webhooks. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R009`.
- **FR-006**: Stream operator agent. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R010`.
- **FR-007**: Owncast Streaming Operations Specialist agent. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R011`.
- **FR-008**: Every prompt states what it changes and waits for approval on each destructive tool it names. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R012`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R001`.
- **SC-002**: No pack term redeclares a core term and no retired IRI base remains. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R003`.
- **SC-003**: The prompt `owncast-chat-moderator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007`.
- **SC-004**: The prompt `owncast-community-manager` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R008`.
- **SC-005**: The prompt `owncast-site-administrator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R009`.
- **SC-006**: The prompt `owncast-stream-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R010`.
- **SC-007**: The prompt `streaming_specialist` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R011`.
- **SC-008**: Every prompt states what it changes and waits for approval on each destructive tool it names. Rows: `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R012`.

## Assumptions

- The `owncast-agent` package keeps the entry point and module layout named in the rows.
- The shared SDK supplies the transport, authentication, retry and certification helpers the rows reuse.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R001` | plan.md Production caller chain | T-001 | tests/test_default_content_surfaces.py::test_default_content_surfaces |
| FR-002 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R003` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-003 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R009` | [plan.md](plan.md) | T-006 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R010` | [plan.md](plan.md) | T-007 | [test-spec.md](test-spec.md) |
| FR-007 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R011` | [plan.md](plan.md) | T-008 | [test-spec.md](test-spec.md) |
| FR-008 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R012` | plan.md Production caller chain | T-009 | tests/test_prompt_approval.py::test_every_prompt_waits_for_approval_on_the_destructive_tools_it_names |

## Cross-connector use cases

The broadcast classes join with the classes other fleet connectors serve through the shared media key of the media-library-link contract. Each competency question joins this connector's classes with the classes served by at least two other fleet connectors.

### CQ-1 Which broadcasts are already in a media library?

- Join keys: the media key: the SHA-256 of the kind, the folded title and the start year
- OWL: MediaItem hasLinkKey LinkKey; hasLinkKey is a sub-property of core:sameMediaItem
- SHACL: every broadcast with a title and a start year has exactly one media key
- UQL: SELECT ?r ?m WHERE { ?r a core:MediaItem ; core:sameMediaItem ?m . ?m a core:MediaItem }

The join properties the ontology declares for this question:

- `:hasLinkKey` joins `:MediaItem` onto the key class `:LinkKey`, a subclass of the declared core class `core:Concept`.

### CQ-2 Which broadcasts were also downloaded or archived by another connector?

- Join keys: the media key shared by the recording and the downloaded artifact
- OWL: MediaItem hasLinkKey LinkKey; two items on the same key are core:sameMediaItem
- SHACL: a broadcast names its title and its start year before it takes a key
- UQL: SELECT ?r ?a WHERE { ?r a core:MediaItem ; core:sameMediaItem ?a . FILTER(?r != ?a) }

The join properties the ontology declares for this question:

- `:hasLinkKey` joins `:MediaItem` onto the key class `:LinkKey`, a subclass of the declared core class `core:Concept`.

### CQ-3 Which broadcasts are also held by more than one library?

- Join keys: the media key shared by every connector that serves the item
- OWL: MediaItem hasLinkKey LinkKey; the derived core:sameMediaItem is symmetric
- SHACL: a refused key leaves the recording and its other edges in the batch
- UQL: SELECT ?m ?x WHERE { ?m core:sameMediaItem ?x . FILTER(?m != ?x) }

The join properties the ontology declares for this question:

- `:hasLinkKey` joins `:MediaItem` onto the key class `:LinkKey`, a subclass of the declared core class `core:Concept`.
