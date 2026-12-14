# Aluminium extrusion material properties

FacadeKit includes a deliberately small, traceable lookup table for selected
extruded aluminium alloy/temper combinations. It returns published minimum
product-property limits for the thickness of the material being checked.

## Source and scope

The minimum tensile and yield values are transcribed from the Australian
Aluminium Council's *Aluminium Extrusion Manual*, December 2023,
Table 13, “Mechanical Property Limits – Extruded Products”, pages 67–68.
The table identifies the cross-section or wall thickness from which the
tensile specimen is taken as the governing thickness band.

The optional elastic modulus is taken separately from Table 28,
“Typical Mechanical Properties”, page 83. It is an average typical value,
not a guaranteed strength value. Where Table 28 does not provide a value for
a listed alloy/temper, FacadeKit returns \`None\` rather than assuming one.

The manual says it is intended, in general, to align with AS/NZS 1866.
It is a material-product reference, not the structural design standard.
Check the current product certificate, exact product standard, alloy, temper,
wall thickness, manufacturing route and project requirements before adopting
any value.

## Supported records

| Alloy | Temper | Thickness band (mm) | Minimum tensile (MPa) | Minimum yield (MPa) |
|---|---|---:|---:|---:|
| 6060 | T5 | 0–12 | 150 | 110 |
| 6060 | T5 | >12–25 | 145 | 105 |
| 6060 | T6 | 0–25 | 205 | 170 |
| 6061 | T6 | All thicknesses | 260 | 240 |
| 6063 | T5 | 0–12 | 150 | 110 |
| 6063 | T5 | >12–25 | 145 | 105 |
| 6063 | T6 | 0–25 | 205 | 170 |
| 6063 | T6 | >25–150 | 185 | 160 |
| 6082 | T5 | 0–6 | 270 | 230 |
| 6082 | T6 | 0–20 | 295 | 255 |
| 6082 | T6 | >20–150 | 310 | 270 |
| 6082 | T6 | >150–200 | 280 | 240 |

Lower thickness boundaries are exclusive and upper boundaries inclusive.
No interpolation or extrapolation is performed.

## Python API

\`\`\`python
from facadekit.materials import get_aluminium_extrusion_material

material = get_aluminium_extrusion_material(
    alloy="6063",
    temper="T5",
    thickness_mm=5.0,
)

print(material.minimum_yield_strength_mpa)  # 110 MPa
print(material.minimum_tensile_strength_mpa)  # 150 MPa
print(material.typical_elastic_modulus_gpa)  # typical value, 69 GPa
\`\`\`

The complete supported list is available through
\`list_aluminium_extrusion_materials()\`.

## Engineering boundaries

- These records are for extruded products only. They must not be applied
  automatically to sheet, plate, castings, weld metal or heat-affected zones.
- Welded and heat-treated material can have locally reduced or altered
  mechanical properties. This lookup does not calculate those reductions.
- The source tables are not a substitute for a supplier's certified material
  test report or product specification.
- The typical elastic modulus is suitable only as a preliminary elastic
  analysis input where appropriate; use project-approved data when available.
- Minimum tensile/yield values are material properties, not member design
  capacities. No section slenderness, local buckling, effective section,
  stability, resistance factor, load combination or connection reduction is
  calculated here.
- FacadeKit does not yet implement AS/NZS 1664.1 section/member resistance
  calculations and does not claim compliance.

## Avoiding a terminology trap

The extrusion manual's “Section Classification” section classifies
manufacturing shapes as solid, semi-hollow and hollow. That is not a structural
plate-element slenderness or local-buckling classification. FacadeKit keeps
those concepts separate.

## Structural design standard reference

The current catalogue entry located for AS/NZS 1664.1 is the 1997 edition,
reconfirmed in 2020, with Amendment 1 published in 1999. It is the limit-state
design specification for aluminium building-type load-carrying members.
The official standard text remains controlled by Standards Australia /
Standards New Zealand and is not reproduced in FacadeKit. Verify the edition,
amendments and project-adopted basis directly before using a standards adapter.
