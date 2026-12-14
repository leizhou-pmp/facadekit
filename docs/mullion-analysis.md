# Mullion beam analysis

This module implements elastic Euler-Bernoulli beam equations for two basic idealisations. It is intended as a transparent starting point for mullion checks, not as a complete facade-member design method.

## Models supported

### Simply supported beam

Supports are idealised as a pin and roller. Supported loading is:

- uniformly distributed load over the full span;
- one concentrated load at any position between the supports;
- a combination of the two.

For span (L), uniformly distributed load (w), point load (P) at distance (a) from the left support, (b=L-a), elastic modulus (E), and second moment of area (I):

[
R_A=\frac{wL}{2}+\frac{Pb}{L}
\qquad
R_B=\frac{wL}{2}+\frac{Pa}{L}
]

The bending moment at a section (x) from the left support is:

[
M(x)=R_Ax-\frac{wx^2}{2}-P\max(0,x-a)
]

The maximum moment is found by checking the point-load position, the supports, and any locations where the shear force changes sign.

For deflection, the module superimposes the full-span UDL solution and the piecewise point-load solution. The maximum deflection location is found numerically by solving the zero-slope condition using bisection. For symmetric load cases, it is at midspan; for eccentric point loads it generally is not.

### Cantilever beam

One end is fixed and the other is free. Supported loading is:

- uniformly distributed load over the full span;
- one concentrated load at any position along the cantilever;
- a combination of the two.

For a point load (P) at distance (a) from the fixed support:

[
V_{fixed}=wL+P
]

[
M_{fixed}=\frac{wL^2}{2}+Pa
]

[
\delta_{tip}=\frac{wL^4}{8EI}
+\frac{Pa^2(3L-a)}{6EI}
]

The maximum bending moment occurs at the fixed support. For downward loads, maximum deflection occurs at the free end.

## Units and sign convention

| Quantity | Unit |
|---|---|
| Span and point-load position | m |
| Uniform load | N/m |
| Point load | N |
| Elastic modulus | Pa (N/m²) |
| Second moment of area | m⁴ |
| Reactions / shear | N |
| Bending moment | N·m |
| Deflection | m |
| Section modulus | m³ |
| Bending stress | MPa |

Loads are entered as non-negative downward magnitudes. Results report reaction and response magnitudes; they do not preserve the sign of a wind load case. Analyse inward and outward wind load cases separately using their magnitudes, and retain load-case direction in the project calculation record.

## Section bending stress

The helper `check_bending_stress` uses:

[
\sigma=\frac{M_{max}}{S}
]

where (S) is the elastic section modulus. The result is converted to MPa. An optional allowable bending stress may be supplied by the engineer. FacadeKit does not infer alloy strength, temper, local buckling resistance, design factors, or code-specific capacity.

## Deflection limit

The helper `check_deflection` compares the calculated maximum deflection with a user-supplied span ratio:

[
\delta_{allow}=\frac{L}{n}
]

For example, (n=250) represents an (L/250) limit. The appropriate limit depends on the project specification, glazing/system requirements, load duration, and governing design basis. The default ratio in the function is only a configurable starting value, not a universal acceptance criterion.

## Limitations

The current beam module does not model:

- partial-span UDLs, support settlement, and rotational spring supports; the multi-span solver is documented separately in [continuous beam analysis](continuous-beam.md);
- multiple point loads;
- variable or non-prismatic sections;
- shear deformation, torsion, warping, lateral-torsional buckling, or local buckling;
- connection flexibility, bracket eccentricity, or support settlement;
- interaction of bending, shear, axial force, and torsion;
- alloy-specific design strength or standards-based resistance factors;
- load combinations or project-specific serviceability criteria.

Do not use these results as a complete member design without checking the actual system, boundary conditions, loading, material properties, and governing standards.
