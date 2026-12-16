# CONN-OWNCAST-AGENT-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Tasks run producer first; a checked task has landed.

- [x] T001 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R002 One typed tool per operation.
- [x] T003 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R003 Pack extends only the core ontology.
- [x] T004 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R004 Serve the scion-sdk 0.17 line: move the pin, relock, and bind the test.
- [ ] T005 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.1 Regenerate the client and the served surface from the pinned owncast openapi.yaml so the 19 unbound operations are served; bound test `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned).
- [ ] T006 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.2 Regenerate the client and the served surface from the pinned owncast openapi.yaml so the 4 method-mismatched bindings match the spec's methods; bound test `tests/test_surface_contracts.py::test_method_mismatches_are_reconciled` (planned).
- [x] T007 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R006 Declare the peer edge of the media-library-link contract on the stream history source and bind the test.
- [ ] T008 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R007 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T009 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R008 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
