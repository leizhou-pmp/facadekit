# Mullion beam analysis

This module implements elastic Euler-Bernoulli beam equations for two basic idealisations. It is intended as a transparent starting point for mullion checks, not as a complete facade-member design method.

## Models supported

### Simply supported beam

Supports are idealised as a pin and roller. Supported loading is:

- uniformly distributed load over the full span;
- a concentrated load at midspan;
- a combination of the two.

For span (L), uniformly distributed load (w), midspan point load (P), elastic modulus (E), and second moment of area (I):

[
R_A=R_B=\frac{wL+P}{2}
]

[
V_{max}=R_A
]

[
M_{max}=\frac{wL^2}{8}+\frac{PL}{4}
]

[
\delta_{max}=\frac{5wL^4}{384EI}+\frac{PL^3}{48EI}
]

Maximum bending moment and deflection occur at midspan for these symmetric load cases.

### Cantilever beam

One end is fixed and the other is free. Supported loading is:

- uniformly distributed load over the full span;
- a concentrated load at the free end;
- a combination of the two.

[
V_{fixed}=wL+P
]

[
M_{fixed}=\frac{wL^2}{2}+PL
]

[
\delta_{tip}=\frac{wL^4}{8EI}+\frac{PL^3}{3EI}
]

Maximum shear and bending moment occur at the fixed end; maximum deflection occurs at the free end.

## Units and sign convention

| Quantity | Unit |
|---|---|
| Span | m |
| Uniform load | N/m |
| Point load | N |
| Elastic modulus | Pa (N/m²) |
| Second moment of area | m⁴ |
| Reactions / shear | N |
| Bending moment | N·m |
| Deflection | m |
| Section modulus | m³ |
| Bending stress | MPa |

Loads are entered as non-negative downward magnitudes. Results report reaction and response magnitudes; they do not preserve the sign of a wind load case. Analyse inward and outward load cases separately using their magnitudes, and retain load-case direction in the project calculation record.

## Section bending stress

The helper `check_bending_stress` uses:

[
\sigma=\frac{M_{max}}{S}
]

where (S) is the elastic section modulus. The result is converted to MPa. An optional allowable bending stress may be supplied by the engineer. FacadeKit does not infer alloy strength, temper, local buckling resistance, design factors, or code-specific capacity.

## Deflection limit

The helper `check_deflection` compares the calculated deflection with a user-supplied span ratio:

[
\delta_{allow}=\frac{L}{n}
]

For example, (n=250) represents an (L/250) limit. The appropriate limit depends on the project specification, glazing/system requirements, load duration, and governing design basis. The default ratio in the function is only a configurable starting value, not a universal acceptance criterion.

## Limitations

The current beam module does not model:

- continuous beams, multi-span systems, or partial-span loading;
- point loads at arbitrary positions;
- variable or non-prismatic sections;
- shear deformation, torsion, warping, lateral-torsional buckling, or local buckling;
- connection flexibility, bracket eccentricity, or support settlement;
- interaction of bending, shear, axial force, and torsion;
- alloy-specific design strength or standards-based resistance factors;
- load combinations or project-specific serviceability criteria.

Do not use these results as a complete member design without checking the actual system, boundary conditions, loading, material properties, and governing standards.
