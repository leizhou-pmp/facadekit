# FacadeKit

**An open-source Python toolkit for facade engineering calculations.**

FacadeKit aims to make common facade-engineering calculations transparent, reproducible, and testable. The first release focuses on general engineering primitives and a carefully scoped wind-pressure utility. Later modules may cover mullions, transoms, aluminium sections, and calculation reports.

> **Engineering notice:** FacadeKit is an early-stage engineering aid, not a substitute for project-specific design, a competent engineer's review, or applicable codes and standards. The initial wind-pressure function implements the basic relationship described below; it does **not** determine site wind speed, terrain multipliers, pressure coefficients, internal pressure, or code compliance.

## Current status

- [x] Python package skeleton
- [x] Unit-aware naming and input validation
- [x] Basic wind pressure calculation: q = 0.5 ρ V²
- [x] Automated tests and continuous integration
- [ ] AS/NZS 1170.2 wind actions adapter (planned; requires verified edition-specific implementation)
- [ ] Mullion and transom analysis (planned)
- [ ] Aluminium section properties database (planned)
- [ ] Engineering report generation (planned)
- [ ] Streamlit interface (planned)

## Installation

Requires Python 3.10 or newer.

```bash
python -m pip install -e ".[dev]"
```

## Quick start

```python
from facadekit.wind import velocity_pressure

# Basic velocity pressure for air density 1.225 kg/m³ and wind speed 40 m/s.
result = velocity_pressure(wind_speed=40.0)
print(f"{result:.1f} Pa")
```

The function uses:

`q = 0.5 × ρ × V²`

where q is in pascals (Pa), ρ is air density in kg/m³, and V is wind speed in m/s. The default density is 1.225 kg/m³. Select a project-appropriate density and design wind speed for real work.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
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
