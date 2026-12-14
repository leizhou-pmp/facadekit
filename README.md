# FacadeKit

**An open-source Python toolkit for facade engineering calculations.**

FacadeKit aims to make common facade-engineering calculations transparent, reproducible, and testable. The current alpha provides general wind-pressure relationships, elastic beam analysis, geometric properties for basic aluminium extrusion idealisations, and an interactive Streamlit calculator.

> **Engineering notice:** FacadeKit is an early-stage engineering aid, not a substitute for project-specific design, a competent engineer's review, or applicable codes and standards. Results depend on user-supplied loads, material properties, section properties, boundary conditions, and acceptance limits. FacadeKit does not currently claim compliance with AS/NZS 1170.2, AS/NZS 1664, or any other design standard.

## Current capabilities

- [x] Basic velocity pressure and net facade pressure
- [x] Panel resultant force and mullion tributary-width line load
- [x] Simply supported beam and cantilever beam with arbitrary single point-load positions
- [x] Multi-span continuous beam solver with per-span UDLs and multiple point loads
- [x] Elastic bending stress and user-defined deflection limit checks
- [x] Solid rectangular, RHS, and composite rectangular section properties
- [x] Interactive Streamlit interface for wind, mullion beam, and section calculations
- [x] Automated tests and GitHub Actions CI
- [ ] Partial-span UDLs, overhangs, support settlement, and rotational springs
- [ ] Arbitrary CAD/extrusion profile import
- [ ] Aluminium alloy/temper design resistance and local buckling
- [ ] AS/NZS 1170.2 and AS/NZS 1664 adapters (planned; require verified edition-specific implementations)
- [ ] Transom analysis, connection checks, and engineering report generation

## Installation

Requires Python 3.10 or newer.

Install the calculation package and development tools:

```bash
python -m pip install -e ".[dev]"
```

Install and run the interactive web app:

```bash
python -m pip install -e ".[app]"
streamlit run app.py
```

## Quick start: wind pressure

```python
from facadekit.wind import velocity_pressure, net_facade_pressure

q = velocity_pressure(wind_speed=40.0)  # 980 Pa at ρ = 1.225 kg/m³
p = net_facade_pressure(
    q,
    external_pressure_coefficient=-0.8,
    internal_pressure_coefficient=0.2,
)
print(f"{p:.0f} Pa")  # -980 Pa
```

## Quick start: continuous beam

```python
from facadekit.beam import BeamPointLoad, continuous_beam

result = continuous_beam(
    span_lengths_m=[4.0, 4.0],
    elastic_modulus_pa=70e9,
    second_moment_area_m4=8e-6,
    udl_n_per_m=[1_000.0, 1_000.0],
    point_loads_by_span=[
        [BeamPointLoad(position_m=2.0, magnitude_n=1_000.0)],
        [],
    ],
)
print(result.support_reactions_n)
for index, span in enumerate(result.spans, start=1):
    print(f"Span {index}: Mpeak = {span.max_bending_moment_nm / 1000:.3f} kN·m")
```

## Quick start: mullion beam

```python
from facadekit.beam import simply_supported_beam, check_deflection
from facadekit.section import rectangular_hollow_section

section = rectangular_hollow_section(0.1, 0.2, 0.005)
beam = simply_supported_beam(
    span_m=3.6,
    elastic_modulus_pa=70e9,
    second_moment_area_m4=section.second_moment_area_x_m4,
    udl_n_per_m=1_000.0,
)
print(f"Maximum moment: {beam.max_bending_moment_nm / 1000:.3f} kN·m")
print(f"Maximum deflection: {beam.max_deflection_m * 1000:.2f} mm")
print(check_deflection(beam, span_to_deflection_limit=250).passes)
```

See [wind calculation notes](docs/wind-loads.md), [mullion beam analysis](docs/mullion-analysis.md), [continuous beam analysis](docs/continuous-beam.md), [section properties](docs/section-properties.md), and [running the web app](docs/web-app.md).

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## Principles

1. **Transparent:** show equations, assumptions, units, and limitations.
2. **Testable:** include automated tests and independently checkable examples.
3. **Modular:** keep calculation logic independent of user interfaces.
4. **Standards-aware:** identify standard editions and clauses when a standards adapter is implemented; do not imply compliance without validation.
5. **Practical:** prioritize workflows used by facade engineers.

## Contributing

Please read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. Bug reports should include inputs, expected results, actual results, units, and the source of the expected result.

## License

MIT. See [LICENSE](LICENSE).
