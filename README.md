# FacadeKit

**An open-source Python toolkit for facade engineering calculations.**

FacadeKit aims to make common facade-engineering calculations transparent,
reproducible, and testable. The alpha release provides wind-pressure
relationships, elastic mullion/transom and multi-span beam analysis,
geometric properties for basic aluminium extrusion idealisations,
user-defined load-effect combinations, and structured PDF calculation reports.

> **Engineering notice:** FacadeKit is an engineering aid, not a substitute for
> project-specific design, competent engineering review, or applicable codes
> and standards. Results depend on user-supplied loads, material properties,
> section properties, boundary conditions, and acceptance limits. It does not
> claim compliance with AS/NZS 1170.2, AS/NZS 1664, or any other design standard.

## Current capabilities

- [x] Basic velocity pressure and net facade pressure
- [x] Panel resultant force and mullion tributary-width line load
- [x] Simply supported beam and cantilever beam with arbitrary single point-load positions
- [x] Multi-span continuous beam with full- and partial-span UDLs and multiple point loads
- [x] Elastic bending stress and user-defined deflection-limit checks
- [x] Solid rectangular, RHS, and composite rectangular section properties
- [x] Traceable minimum mechanical-property lookup for selected aluminium extrusions
- [x] Pressure-derived transom line load and elastic demand analysis
- [x] Generic load-effect combinations and component-wise envelopes
- [x] Structured calculation report payload and optional PDF export
- [x] Streamlit interface with wind, beam, transom, load-combination, material, and report pages
- [x] Automated tests and GitHub Actions CI

Not implemented: code-specific wind-speed/pressure coefficient derivation,
AS/NZS 1664 aluminium design capacity, local buckling, torsional/warping
properties, support settlement, rotational springs, overhangs, variable EI,
connections, and certification of design compliance.

## Use FacadeKit in your browser

FacadeKit can be deployed as a browser-based app on Streamlit Community Cloud.
You do not need to install Python or run a local server after deployment.

[![Deploy to Streamlit](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://share.streamlit.io/)

Deployment instructions: [docs/web-app.md](docs/web-app.md#deploy-a-public-web-app).

The public app is accessible to anyone who has its URL. Do not enter confidential
client information, unpublished project data, personal information, or sensitive
engineering documents. The app is an alpha engineering aid, not a certified
design system.

## Installation

Python 3.10 or newer:

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

Run the interactive app and enable PDF export:

```bash
python -m pip install -e ".[app,pdf]"
streamlit run app.py
```

The transom, load-combination, and report-builder tools appear as Streamlit
pages in the left navigation.

## Quick start: wind pressure

```python
from facadekit.wind import velocity_pressure, net_facade_pressure

q = velocity_pressure(wind_speed=40.0)  # 980 Pa at rho = 1.225 kg/m3
p = net_facade_pressure(
    q,
    external_pressure_coefficient=-0.8,
    internal_pressure_coefficient=0.2,
)
print(f"{p:.0f} Pa")  # -980 Pa (outward suction)
```

## Quick start: partial-span load on a continuous beam

```python
from facadekit.beam import BeamDistributedLoad, continuous_beam

result = continuous_beam(
    span_lengths_m=[4.0, 4.0],
    elastic_modulus_pa=70e9,
    second_moment_area_m4=8e-6,
    distributed_loads_by_span=[
        [BeamDistributedLoad(1.0, 3.0, 1_000.0)],
        [],
    ],
)
print(result.support_reactions_n)
print(result.spans[0].max_bending_moment_nm)
```

## End-to-end transom and PDF example

After installing the optional PDF dependency, run:

```bash
python -m pip install -e ".[pdf]"
python examples/transom_report.py
```

The example writes `facadekit-transom-example.pdf` in the working directory.
All coefficients and combination factors in the example are illustrative only.

## Quick start: load combinations

```python
from facadekit.load_combinations import LoadCombination, combine_load_effects

cases = {
    "G": {"M_kNm": 12.0, "V_kN": 4.0},
    "W": {"M_kNm": -9.0, "V_kN": 5.0},
}
combination = LoadCombination("Project-defined", {"G": 1.2, "W": 1.5})
print(combine_load_effects(cases, combination))
```

Load factors are always supplied by the engineer; FacadeKit does not prescribe
jurisdiction-specific ULS/SLS factors.

## Documentation

- [Wind loads](docs/wind-loads.md)
- [Mullion beam analysis](docs/mullion-analysis.md)
- [Continuous beam analysis](docs/continuous-beam.md)
- [Independent beam reference benchmarks](docs/reference-benchmarks.md)
- [Aluminium extrusion material properties](docs/aluminium-materials.md)
- [Partial-span distributed loads](docs/partial-distributed-loads.md)
- [Load combinations](docs/load-combinations.md)
- [Transom analysis](docs/transom-analysis.md)
- [Calculation report export](docs/calculation-reports.md)
- [Section properties](docs/section-properties.md)
- [Web app](docs/web-app.md)
- [Engineering calculation policy](docs/engineering-policy.md)
- [Development roadmap](docs/development-roadmap.md)

## Engineering principles

1. Show equations, units, sign conventions, assumptions and limitations.
2. Keep calculation code independent of user interfaces.
3. Verify with automated tests and independently checkable reference cases.
4. Identify exact standard editions and clauses when standards adapters are added.
5. Never imply compliance based on a limited formula or example.

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).
MIT License. See [LICENSE](LICENSE).
