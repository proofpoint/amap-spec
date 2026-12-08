# draft-rapp-ammp-01: normative ledger

Every normative sentence (RFC 2119 keyword) that a Stage 1 step changes, adds,
removes or moves has one row here. Outcomes and what each row must name are in
`revision/DESIGN.md` section 3. The verifier checks this file against
`draft/tools/normdiff.py`; a normative change with no row fails the step.

Row ids are `<step>-<n>`. Quote the -00 sentence briefly enough to find it (its
first words and its section anchor). For `move` steps, one row may cover a whole
moved section if a script confirms every sentence in it arrived verbatim; name the
script and its output in the row.

| Id | Section (anchor) | -00 sentence (start) | Outcome | New text, or where the property is stated | Mechanism now lives |
|---|---|---|---|---|---|
| 02-1 | `sec-peer` and its 17 subsections | all 126 normative sentence instances (124 distinct ids) of "The Peer-Origin Profile (Optional)" | move | Companion `draft/peer/draft-ammp-peer.xml`, same anchors (`sec-peer` …). Verbatim per `python3 revision/steps/02-move-check.py rev-01`: "normative sentences: 136 left the core, 136 arrived in the companion, 0 new in the core; 133 of the moved are in coverage scope"; "coverage entries moved: 133; fixtures.toml entries moved: 2"; "move-check: OK" (the 136 are this row's 124 and rows 02-2 to 02-13) | — |
| 02-2 | `sec-10-2` (peer-notice row) | "message.{in_reply_to, …}; in_reply_to is REQUIRED on a reply" (`d96fd6ce61e0`) | move | Companion `sec-peer-conformance`, table row | — |
| 02-3 | `sec-10-2` (peer-control row) | "policy_code (REQUIRED with cause policy)" (`c2d64bfbdd73`) | move | Companion `sec-peer-conformance`, table row | — |
| 02-4 | `sec-10-3` | "MUST produce Peer Notices valid against the peer-notice schema" (`698bcd993c91`) | move | Companion `sec-peer-conformance` | — |
| 02-5 | `sec-10-3` | "MUST refuse to emit into peer/ any document that would fail that schema" (`65f0fe37761a`) | move | Companion `sec-peer-conformance` | — |
| 02-6 | `sec-10-3` | "MUST uphold the operational obligations of the profile" (`3d6100731ce6`) | move | Companion `sec-peer-conformance` | — |
| 02-7 | `sec-10-3` | "if it verifies peer traffic from other hosts, MUST reach every step's expected outcome" (`1e366d94a5cf`) | move | Companion `sec-peer-conformance` | — |
| 02-8 | `sec-10-3` | "MUST accept every valid peer-* fixture and MUST reject every invalid peer-* fixture" (`4591b7b29b22`) | move | Companion `sec-peer-conformance` | — |
| 02-9 | `sec-10-3` | "MUST derive the origin class from the tree alone" (`e4d9511f1ed2`) | move | Companion `sec-peer-conformance` | — |
| 02-10 | `sec-10-3` | "MUST tolerate unknown members on a Peer Notice" (`7c2e44006304`) | move | Companion `sec-peer-conformance` | — |
| 02-11 | `app-h` | "The validator then runs fixtures/peer-signed/check_cases.py, which checks three further sets" (`bfeab25f5f62`) | move | Companion `app-h` (outside coverage scope, as in the core) | — |
| 02-12 | `app-h` | "cases/: 114 sequences of candidates and events" (`dcda60002507`) | move | Companion `app-h` | — |
| 02-13 | `app-h` | "Single-step cases break exactly one rule" (`709e787f64dc`) | move | Companion `app-h` | — |
| 03-1 | `sec-directory` | all 12 normative sentences of "The Peer Directory" ("A Runtime MAY publish, at the Agent's Namespace root" … "The Runtime MUST log the failure.") | move | Companion `draft/peer/draft-ammp-peer.xml` `sec-directory`, same anchor. Verbatim per `python3 revision/steps/03-move-check.py rev-01`: "normative sentences: 26 left the core, 26 arrived in the companion, 0 new in the core; 25 of the moved are in coverage scope"; "split: 2 core sentences replaced by 2 in the core and 2 in the companion"; "coverage entries moved: 25 (12 classified in the move); fixtures.toml entries moved: 0; examples moved: 1"; "move-check: OK" (the 26 moved are rows 03-1 to 03-5; the split is rows 03-6 and 03-7). The 12 were baseline in the core and arrive classified (11 operational, 1 fixture): a classification, not a normative change | — |
| 03-2 | `sec-roster` | all 11 normative sentences of "The Fleet Roster" ("A Runtime MAY publish a fleet roster" … "MUST convey that membership is neither authorisation …") | move | Companion `sec-roster`, same anchor; coverage entries unchanged | — |
| 03-3 | `sec-10-2` (directory row) | "(the artifact itself is OPTIONAL — ); if present: router, written_at, delegate_to, mail_to" (`c71c1487ada2`) | move | Companion `sec-peer-conformance`, table row | — |
| 03-4 | `sec-10-2` (roster row) | "(the artifact itself is OPTIONAL — ); if present: contract_version, router, written_at, members[] …" (`3d204103674f`) | move | Companion `sec-peer-conformance`, table row | — |
| 03-5 | `app-directory` | "(Normative.) JSON Schema 2020-12 ; governs the optional peer directory … which a Runtime MAY publish at <agent-id>/directory.json" (`5b015b4f17c3`) | move | Companion `app-directory` (outside coverage scope, as in the core) | — |
| 03-6 | `sec-10-2` | "contract_version is REQUIRED on the Submit Request, the Deliver Notice, the Inbound Message, the Result, the Peer Notice and the Fleet Roster." (`715f9f1eca20`) | keep | Split, requirement unchanged. Core `sec-10-2`: "contract_version is REQUIRED on the Submit Request, the Deliver Notice, the Inbound Message and the Result." (`ef6332307067`). Companion `sec-peer-conformance`: "contract_version is REQUIRED on the Peer Notice and the Fleet Roster." (`886a1cb31145`) | — |
| 03-7 | `sec-10-2` | "It is OPTIONAL on the Binding Record () and the Peer Directory, and the signed Peer Statement and Control Notice carry their own version member, v, instead." (`696dd4a58b5a`) | keep | Split, requirement unchanged. Core `sec-10-2`: "It is OPTIONAL on the Binding Record ()." (`bccfc4f93264`). Companion `sec-peer-conformance`: "It is OPTIONAL on the Peer Directory, and the signed Peer Statement and Control Notice carry their own version member, v, instead." (`07d4bc058dc6`) | — |
| 04-1 | `sec-hist-versioning` | "A prior revision of the profile said only that a Connector "MAY present peer bodies …"" (`745e718f6cb7`) | demote | History, not a requirement. The live rule is in the companion, `sec-peer-presentation` | History: the Historical Background appendix of draft-rapp-ammp-00 (Datatracker; git) |
| 04-2 | `sec-draft-the-protocol-is-amap-…` (3.1.0 entry) | "Two new schemas (): the statement a sending Runtime signs with Ed25519 …" (`435905c9f293`) | demote | History. The live rules are in the companion, `sec-peer-stmt`, `sec-peer-control`, `app-f` and `app-h` | History: draft-rapp-ammp-00's appendix (Datatracker; git) |
| 04-3 | `sec-draft-the-protocol-is-amap-…` (3.1.0 entry) | "Outbound extension space. outbound/ext/<name>/ is defined as a Connector-owned side channel a Runtime MAY read …" (`8ed8b7eea1c9`) | demote | History. The live rule is in the core, `sec-4-1` ("Outbound extension space") | History: `spec/contract.md` §7 (v3.1.0 entry); draft-rapp-ammp-00's appendix |
| 04-4 | `sec-deletion-rights-read-only-inbound` (2.3.0 entry) | "It also pinned three previously implicit reason_code rules: … a keyworded SHOULD …" (`d4a5c6c098b7`) | demote | History. The live rule is in the core, `sec-6-1` (`reason_code`) | History: `spec/contract.md` §7 (v2.3.0 entry); draft-rapp-ammp-00's appendix |
| 04-5 | `sec-attachments-and-contractversion-required` (2.0.0 entry) | "It added attachment support in both directions … and made contract_version REQUIRED …" (`105b277a4d04`) | demote | History. The live rule is in the core, `sec-10-2` (`contract_version` is REQUIRED) | History: `spec/contract.md` §7; draft-rapp-ammp-00's appendix |
