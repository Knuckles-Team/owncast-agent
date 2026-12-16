# CONN-OWNCAST-AGENT-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py::test_default_content_surfaces` | `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. |
| T-002 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R002` | `tests/test_tool_surface.py::test_every_tool_is_typed_and_no_router_is_served` | No served tool takes an `action` or `params_json` argument and no router tool exists. |
| T-003 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R003` | `tests/test_pack_extends_core.py` | No core term is redeclared and no retired IRI base remains. |
| T-004 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007` | `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` |
| T-005 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007` | `tests/test_repo_video_source.py::test_the_video_source_stays_inside_the_sentence_ceiling` |
| T-006 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007` | `tests/test_repo_video_source.py::test_the_video_source_names_its_grounding` |
| T-007 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007` | `tests/test_repo_video_source.py::test_the_video_source_holds_no_private_content` |
| T-008 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` |
| T-009 | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R008` | `tests/test_repo_video_source.py::test_the_readme_links_the_video_by_release_asset_url` |

## Negative and boundary cases

Each proving test above includes the refusal or error case that its row names. A vendor outage or an unauthorised call must return the SDK typed error.

## Quality and release proof

Run `uv run pytest tests` and `pre-commit run --all-files` from the repository root. A planned test is added by the code change that lands the row.

## Row test entries

- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007`: `tests/test_repo_video_source.py::test_the_video_source_shape_is_valid` (with the ceiling, grounding and privacy tests beside it): the committed source validates against its shape, stays inside the sentence ceiling, names the document each sentence echoes, and holds no private content.
- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R008`: `tests/test_repo_video_source.py::test_the_scene_content_digest_matches_the_sources` (with the release-asset embed test beside it): the recorded scene content digest matches the committed scene sources, and the README links the video by release asset URL.

- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R004`: `tests/test_scion_0_17.py::test_the_scion_sdk_0_17_line_is_served` — parses pyproject.toml, asserts every scion-sdk requirement holds >=0.17.1,<0.18, reads uv.lock for a resolved 0.17.x scion-sdk, and imports the SDK RefusalError the served refusals ride on.
- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.1`: `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned; the regenerating change adds the test): every listed operation is served by exactly one typed tool with its contract, link and location, and a second generation pass is byte-identical to the committed surface.
- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.2`: `tests/test_surface_contracts.py::test_method_mismatches_are_reconciled` (planned; the regenerating change adds the test): every served binding's `(verb, path)` pair matches the pinned owncast openapi.yaml for its operation, and a second generation pass is byte-identical to the committed surface.
- `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R006`: `tests/test_media_link_emission.py::test_a_titled_broadcast_carries_the_key_the_contract_mints` — syncs recorded broadcasts through the SDK source sync and asserts the edge, the shared key node, the case and punctuation folding, the absent key of an untitled broadcast and the per-edge refusal of an unusable title.

## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R004` | n/a: the row reads a manifest and a lock, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: the manifest and the lock resolve whole or not at all | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R004` (the bound test fails when a pin leaves the 0.17 line or the lock resolves another line) |
| `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.1` | n/a: the generation validates the pinned openapi.yaml before any surface change | n/a: the generation input is the pinned openapi.yaml; a missing or unparsable spec refuses the generation before any surface changes | n/a: regeneration is a single build-time pass; no runtime state | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.1` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.1` (regeneration is deterministic: same input spec, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token handling | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.1` (a regeneration against a new openapi.yaml version re-points the pinned spec and re-proves the row) |
| `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.2` | n/a: the generation validates the pinned openapi.yaml before any surface change | n/a: the generation input is the pinned openapi.yaml; a missing or unparsable spec refuses the generation before any surface changes | n/a: regeneration is a single build-time pass; no runtime state | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.2` (a partially regenerated surface is never committed; the pass is all-or-nothing and the suite must stay green) | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.2` (regeneration is deterministic: same input spec, byte-identical output) | n/a: no runtime limit; the generation budget is set by the builder, not the served surface | n/a: the tool surface is the boundary; upstream auth stays with the existing token handling | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.2` (a regeneration against a new openapi.yaml version re-points the pinned spec and re-proves the row) |
| `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R006` | n/a: the row reads one history entry of the session log | n/a: the contract registry ships in the SDK | n/a: a sync reads each record once and keeps no shared state | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R006` (a refused key leaves the record and its other edges in the batch) | n/a: the key is a pure function of the entry, so a replay mints the same node | n/a: the edge adds one normalizer call per broadcast | n/a: the row holds no credential | n/a: the title field is additive in the session log and the edge is removed with the declaration |
| `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007` | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007` (an empty sentence or a broken palette color refuses, named by the bound test) | n/a: the bound test reads no external service | n/a: one test process reads the files | n/a: validation refuses before any upload | n/a: the suite reruns identically | n/a: the suite bounds the run | n/a: the test reads the checkout only | n/a: no state persists between releases |
| `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R008` | `CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R008` (a stale digest refuses before any upload) | n/a: the README holds a plain release URL | n/a: one release cuts per version | n/a: a missing asset fails the release procedure | n/a: cutting the release is idempotent | n/a: the release procedure bounds the run | n/a: only the owner cuts a release | n/a: a removed release fails the embed check |
