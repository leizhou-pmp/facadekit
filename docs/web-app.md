# Running the FacadeKit web app

FacadeKit includes an optional Streamlit interface for trying the current calculation modules without writing Python code.

## Installation

From the repository root:

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\\Scripts\\Activate.ps1
python -m pip install -e ".[app]"
```

## Start the app

```bash
streamlit run app.py
```

Streamlit prints a local URL (normally `http://localhost:8501`). Open it in a browser.

## Available pages

The app has three tabs:

1. **Wind pressure:** calculate basic velocity pressure, net facade pressure, panel resultant force, and mullion line load from user inputs.
2. **Mullion beam:** analyse a simply supported beam or cantilever using a selected solid rectangle or RHS section.
3. **Section properties:** inspect geometric properties for a solid rectangle or RHS.

## Important limitations

The app is a convenience interface over the same alpha calculation functions. It does not add code-specific design calculations. It currently does not determine regional wind speeds, terrain factors, pressure coefficients, alloy design strengths, local buckling, connection capacity, or project-specific load combinations.

Beam loads are treated as downward magnitudes. Opposite wind directions should be analysed as separate cases. The current beam models support only the load patterns documented in [mullion beam analysis](mullion-analysis.md).

Do not rely on an app status, colour, or displayed value as approval for construction. A competent engineer must independently review the design basis and results.
