# Running the FacadeKit web app

FacadeKit includes an optional Streamlit interface for using the alpha calculation
modules without writing Python code.

## Install

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[app,pdf]"
```

## Start

```bash
streamlit run app.py
```

Streamlit prints a local URL, normally `http://localhost:8501`.

## Available tools

The main app tabs include:

1. **Wind pressure:** basic velocity pressure, net facade pressure, panel resultant,
   and mullion tributary-width line load from user-entered values.
2. **Mullion beam:** simply supported or cantilever beam analysis using a solid
   rectangular or RHS idealisation.
3. **Continuous beam:** two to five spans in the current UI, with span-specific
   full-span UDLs and a point load per span. The Python API accepts multiple point
   loads and partial-span distributed loads.
4. **Section properties:** geometric properties for a solid rectangle or RHS.

The left navigation also contains:

- **Transom:** pressure-to-line-load conversion, elastic beam demand checks and PDF export.
- **Load combinations:** user-defined factors applied to user-entered scalar effects.
- **Report builder:** generate a PDF record from verified input and result data.

## Important limitations

The UI is a convenience interface over the Python calculation functions. It
does not determine regional wind speeds, terrain factors, pressure coefficients,
alloy design strengths, local buckling, connection capacity, or standard-specific
ULS/SLS combinations.

Beam loads are treated as downward magnitudes in the beam solvers. Opposite wind
directions should be analysed as separate cases. The continuous beam solver assumes
constant EI, rigid continuity and vertical support restraints at every support.
See the individual calculation notes for further assumptions.

A report is only a formatted record of supplied information; it is not an independent
calculation check or certification. Do not treat a displayed status, colour or value
as approval for construction. The responsible engineer must independently review
the design basis, inputs, load cases, section properties, material properties and
results.
