# Engineering calculation policy

FacadeKit is intended to support engineering work, not replace engineering judgement.

Every calculation module should document:

- Physical model and governing equation.
- Input and output units.
- Sign convention and coordinate system, where relevant.
- Assumptions and applicability limits.
- Source references, including edition and clause when a standard is used.
- Independent verification examples and automated tests.
- Known omissions and cases requiring specialist review.

## Standards

Standards-based functionality must identify the exact standard and edition implemented. The project must not claim compliance based only on a matching equation or a limited example. Standards text, tables, and figures must not be reproduced without appropriate permission.

## Review

Users remain responsible for checking project inputs, selected design criteria, local requirements, and engineering outputs before use in design or construction.
