# FacadeKit

**An open-source Python toolkit for facade engineering calculations.**

FacadeKit aims to make common facade-engineering calculations transparent, reproducible, and testable. The first development milestone covers general wind-pressure relationships for facade panels and supporting members.

> **Engineering notice:** FacadeKit is an early-stage engineering aid, not a substitute for project-specific design, a competent engineer's review, or applicable codes and standards. The current wind module calculates pressure and load effects from user-supplied wind speeds, reference pressures, and coefficients. It does **not** determine code design wind speed, terrain multipliers, aerodynamic coefficients, internal pressure coefficients, or code compliance.

## Current status

- [x] Python package skeleton
- [x] Input validation and unit-aware APIs
- [x] Basic velocity pressure: q = 0.5 ρ V²
- [x] Net facade pressure from external and internal components
- [x] Panel resultant force
- [x] Mullion tributary-width line load
- [x] Automated tests and continuous integration
- [ ] AS/NZS 1170.2 wind actions adapter (planned; requires verified edition-specific implementation)
- [ ] Mullion and transom structural analysis (planned)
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
from facadekit.wind import (
    mullion_line_load_kN_per_m,
    net_facade_pressure,
    panel_resultant_force_kN,
    velocity_pressure,
)

q = velocity_pressure(wind_speed=40.0)  # 980 Pa at ρ = 1.225 kg/m³
p = net_facade_pressure(
    external_velocity_pressure_pa=q,
    external_pressure_coefficient=-0.8,
    internal_pressure_coefficient=0.2,
)
panel_force = panel_resultant_force_kN(p, panel_area_m2=3.6)
mullion_load = mullion_line_load_kN_per_m(p, tributary_width_m=1.5)

print(f"Net pressure: {p:.0f} Pa")
print(f"Panel resultant: {panel_force:.3f} kN")
print(f"Mullion line load: {mullion_load:.3f} kN/m")
```

Expected output:

```text
Net pressure: -980 Pa
Panel resultant: -3.528 kN
Mullion line load: -1.470 kN/m
```

See [Wind calculation notes](docs/wind-loads.md) for equations, assumptions, sign convention, and limitations.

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
