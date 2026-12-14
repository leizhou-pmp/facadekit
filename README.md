# FacadeKit

**An open-source Python toolkit for facade engineering calculations.**

FacadeKit aims to make common facade-engineering calculations transparent, reproducible, and testable. The project currently provides basic wind-pressure calculations and elastic beam analysis for common facade-member idealisations.

> **Engineering notice:** FacadeKit is an early-stage engineering aid, not a substitute for project-specific design, a competent engineer's review, or applicable codes and standards. Results depend on user-supplied loads, material properties, section properties, boundary conditions, and acceptance limits. FacadeKit does not currently claim compliance with AS/NZS 1170.2, AS/NZS 1664, or any other design standard.

## Current capabilities

- [x] Basic velocity pressure: q = 0.5 ρ V²
- [x] Net facade pressure from user-supplied external and internal coefficients
- [x] Panel resultant force and mullion tributary-width line load
- [x] Simply supported beam: full-span UDL and midspan point load
- [x] Cantilever beam: full-span UDL and free-end point load
- [x] Elastic bending stress and user-defined deflection limit checks
- [x] Automated tests and GitHub Actions CI
- [ ] AS/NZS 1170.2 wind actions adapter (planned; requires verified edition-specific implementation)
- [ ] Continuous beams and partial-span load cases
- [ ] Aluminium section properties database
- [ ] Transom analysis and connection checks
- [ ] Engineering report generation and Streamlit interface

## Installation

Requires Python 3.10 or newer.

```bash
python -m pip install -e ".[dev]"
```

## Quick start: wind pressure

```python
from facadekit.wind import velocity_pressure, net_facade_pressure

q = velocity_pressure(wind_speed=40.0)  # 980 Pa at ρ = 1.225 kg/m³
p = net_facade_pressure(q, external_pressure_coefficient=-0.8,
                        internal_pressure_coefficient=0.2)
print(f"{p:.0f} Pa")  # -980 Pa
```

## Quick start: mullion beam

```python
from facadekit.beam import simply_supported_beam, check_deflection

result = simply_supported_beam(
    span_m=3.6,
    elastic_modulus_pa=70e9,
    second_moment_area_m4=8.0e-6,
    udl_n_per_m=1_470.0,
)
print(f"Maximum moment: {result.max_bending_moment_nm / 1000:.3f} kN·m")
print(f"Maximum deflection: {result.max_deflection_m * 1000:.2f} mm")
print(check_deflection(result, span_to_deflection_limit=250).passes)
```

See [wind calculation notes](docs/wind-loads.md) and [mullion beam analysis](docs/mullion-analysis.md) for equations, units, assumptions, and limitations.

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
