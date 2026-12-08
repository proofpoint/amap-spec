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
