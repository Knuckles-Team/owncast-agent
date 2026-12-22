# CONN-OWNCAST-AGENT-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Tasks run producer first; a checked task has landed.

- [x] T001 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R002 One typed tool per operation.
- [x] T003 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R003 Pack extends only the core ontology.
- [x] T004 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R004 Run on the scion-sdk the connector declares: bind the installed-version test.
- [ ] T005 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.1 Regenerate the client and the served surface from the pinned owncast openapi.yaml so the 19 unbound operations are served; bound test `tests/test_surface_contracts.py::test_every_unbound_operation_is_served` (planned).
- [ ] T006 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R005.2 Regenerate the client and the served surface from the pinned owncast openapi.yaml so the 4 method-mismatched bindings match the spec's methods; bound test `tests/test_surface_contracts.py::test_method_mismatches_are_reconciled` (planned).
- [x] T007 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R006 Declare the peer edge of the media-library-link contract on the stream history source and bind the test.
- [x] T008 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R021 Serve the metrics page as one read and bind the test.
- [x] T009 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R022 Send the favicon and the sign-in form and bind the tests.
- [x] T010 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R018 State in every prompt what it changes and what waits for approval, and bind the test.
- [x] T011 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R023 Declare every change destructive and bind the tests.
- [x] T012 [US1] CONN-OWNCAST-AGENT-CONNECTOR-CONTENT-R024 Serve both configurations as closed models without secrets and bind the tests.
