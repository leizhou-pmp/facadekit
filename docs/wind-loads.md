# Wind pressure and facade load effects

This note describes the general mechanics implemented in `facadekit.wind`. The module deliberately separates physical load-effect calculations from the code-specific process used to establish design wind speeds and pressure coefficients.

## 1. Velocity pressure

The function `velocity_pressure(wind_speed, air_density=1.225)` calculates:

`q = 0.5 × ρ × V²`

where:

- `q` is velocity pressure in pascals (Pa);
- `ρ` is air density in kilograms per cubic metre (kg/m³);
- `V` is wind speed in metres per second (m/s).

The result is a basic physical velocity-pressure value. It is not, by itself, a design wind pressure for a building or facade.

## 2. Net facade pressure

The function `net_facade_pressure(q_external, Cpe, q_internal, Cpi)` calculates:

`p_net = q_external × Cpe − q_internal × Cpi`

where:

- `q_external` is the external reference velocity pressure in Pa;
- `Cpe` is the external pressure coefficient;
- `q_internal` is the internal reference velocity pressure in Pa;
- `Cpi` is the internal pressure coefficient.

When `q_internal` is omitted, the function uses `q_external`. This is a convenience default, not a design rule. Supply different reference pressures where the project's design method requires them.

### Sign convention

- Positive `p_net`: inward pressure acting on the facade.
- Negative `p_net`: outward suction acting on the facade.

The sign is retained in all subsequent force and line-load results. Do not discard it when checking load cases or combinations.

## 3. Panel resultant force

The function `panel_resultant_force_kN(p_net, panel_area_m2)` calculates:

`F = p_net × A`

For pressure in Pa and area in m², the result is converted from newtons to kilonewtons:

`F_kN = p_net × A / 1,000`

This is the resultant force for a uniform pressure over the supplied area. It does not establish support reactions or local plate stresses.

## 4. Mullion line load

The function `mullion_line_load_kN_per_m(p_net, tributary_width_m)` calculates:

`w_kN/m = p_net × b / 1,000`

where `b` is the mullion tributary width in metres. The result assumes uniform pressure over the tributary width and a consistent tributary-width definition along the member.

This function does not analyse the mullion's bending, deflection, torsion, connection forces, or support conditions.

## 5. Worked example

Assume the following illustrative inputs:

| Input | Value |
|---|---:|
| Wind speed | 40 m/s |
| Air density | 1.225 kg/m³ |
| External coefficient, Cpe | -0.8 |
| Internal coefficient, Cpi | 0.2 |
| Panel area | 3.6 m² |
| Mullion tributary width | 1.5 m |

First:

`q = 0.5 × 1.225 × 40² = 980 Pa`

Using the same reference pressure internally and externally:

`p_net = 980 × (-0.8) − 980 × 0.2 = -980 Pa`

Then:

- Panel resultant force: `-980 × 3.6 / 1,000 = -3.528 kN`
- Mullion line load: `-980 × 1.5 / 1,000 = -1.470 kN/m`

The negative signs indicate outward suction under the stated convention.

## 6. Scope and limitations

The current implementation does not calculate or select:

- regional wind speed, annual probability, direction or shielding multipliers;
- terrain/height multipliers, topography or other site factors;
- external or internal pressure coefficients;
- local pressure zones, edge/corner zones or area-dependent coefficients;
- dominant openings, permeability, dynamic response or load combinations;
- member bending, shear, deflection, buckling, glass stresses or connection capacity.

Those inputs and checks must be established from the applicable project design basis and verified by a competent engineer. A standards adapter must identify the exact standard edition, clauses, assumptions, and independent verification cases before any compliance claim is made.
