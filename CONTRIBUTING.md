# Contributing to FacadeKit

FacadeKit is an engineering calculation toolkit. Contributions must prioritize
traceability, independent verification and clear limits of applicability.

## Development setup

Use Python 3.10 or newer:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev,app,pdf]"
pytest
ruff check .
python -m build
```

## Before opening an issue or pull request

- Search existing issues and discussions first.
- Keep numerical calculation logic independent of Streamlit and report rendering.
- State the engineering purpose, supported model, units and sign convention.
- Include references with edition and clause where standards are involved.
- Do not upload confidential project, client or personal information.

## Pull request requirements

A useful pull request should include:

1. A concise summary and motivation.
2. Tests for normal, boundary, invalid and equilibrium cases as applicable.
3. An independently checkable worked example or reference solution.
4. Documentation of governing equations, assumptions, supported ranges and omissions.
5. Updated examples and API exports when adding a public feature.

## Engineering validation policy

Do not claim a standards implementation unless the exact edition, clauses,
interpretation and relevant cases have been checked. Do not copy copyrighted
standards tables, figures or prose into the repository. Do not tune tests just
to force agreement with a reference. Report discrepancies and explain how
expected results were obtained.

## Review expectations

The maintainer may ask for additional independent verification, narrow the
supported scope, or defer a contribution that cannot be substantiated. Code
passing CI means the software tests passed; it does not establish structural
adequacy or code compliance.
