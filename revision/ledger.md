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
