# Continuous multi-span beam analysis

FacadeKit's `continuous_beam` function analyses a prismatic Euler-Bernoulli beam with two or more spans and a vertical support at every span node.

## Structural idealisation

- Vertical displacement is restrained at every support.
- Rotations remain free at the end supports.
- Rotation is continuous across each internal support, representing a continuous member.
- Elastic modulus (E) and second moment of area (I) are constant across all spans.
- Each span may have its own full-span uniformly distributed load.
- Each span may contain multiple partial-span uniform load patches; patches may overlap and are additive.
- Each span may contain multiple point loads at arbitrary positions.

The solution is assembled from the rotational part of the standard Euler-Bernoulli beam-element stiffness matrix. Consistent nodal loads are used for uniformly distributed and concentrated loads. The resulting small linear system is solved for the support rotations; support reactions are then recovered from element end actions.

## API

```python
from facadekit.beam import BeamDistributedLoad, BeamPointLoad, continuous_beam

result = continuous_beam(
    span_lengths_m=[4.0, 4.0],
    elastic_modulus_pa=70e9,
    second_moment_area_m4=8e-6,
    udl_n_per_m=[1_000.0, 1_000.0],
    point_loads_by_span=[
        [BeamPointLoad(position_m=2.0, magnitude_n=1_000.0)],
        [],
    ],
    distributed_loads_by_span=[
        [BeamDistributedLoad(start_m=1.0, end_m=3.0, magnitude_n_per_m=500.0)],
        [],
    ],
)
```

- `span_lengths_m`: two or more span lengths in m.
- `elastic_modulus_pa`: constant elastic modulus in Pa.
- `second_moment_area_m4`: constant second moment of area in m⁴.
- `udl_n_per_m`: one scalar applied to all spans, or one full-span UDL per span in N/m.
- `point_loads_by_span`: one list per span; each `BeamPointLoad` contains a position from that span's left end (m) and downward magnitude (N).
- `distributed_loads_by_span`: optional list per span; each `BeamDistributedLoad` contains a start and end position from that span's left end (m), plus a downward intensity (N/m). Patches may overlap; overlapping intensities are summed.

## Results and sign convention

`ContinuousBeamResult` provides:

- `support_reactions_n`: vertical support reactions, positive upward. Negative values indicate a downward reaction would be required by the idealised model.
- `support_rotations_rad`: solved support rotations.
- `total_applied_load_n`: sum of all applied downward loads.
- `spans`: one `ContinuousSpanResult` per span.

Each span result includes left and right end moments, maximum absolute shear, the signed bending moment at the location of maximum absolute moment, its location, and maximum deflection magnitude with signed value and location.

Bending sign convention is positive sagging and negative hogging. Deflection sign is positive downward.

## Verification

The automated test suite includes the classic two-equal-span, full-span UDL case, partial-patch global force and moment equilibrium, superposition of overlapping patches, and equivalence between adjacent patches and a full-span UDL. For two 4 m spans with (w=1,000 N/m), the expected support reactions are:

- End supports: (3wL/8=1,500 N) each.
- Middle support: (5wL/4=5,000 N).

The internal support moment is (-wL^2/8=-2,000 N·m). Additional tests check global vertical equilibrium, continuity of internal support moments, and asymmetric span loading.

## Limitations

The solver currently does not model:

- linearly varying distributed loads;
- cantilever overhangs or unsupported end overhangs;
- support settlement, spring supports, or rotational springs;
- changes in (E), (I), or section along the member;
- shear deformation, torsion, warping, local buckling, or connection flexibility;
- load combinations or aluminium design resistance.

It is a linear-elastic analysis engine. The stress and deflection checks still require engineer-selected section properties and acceptance criteria, and do not constitute code compliance or a complete member design.
