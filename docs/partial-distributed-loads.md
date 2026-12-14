# Partial-span distributed loads

Use `BeamDistributedLoad(start_m, end_m, magnitude_n_per_m)` in
`distributed_loads_by_span` to apply additive uniform load patches to a
continuous-beam span.

- Positions are measured from the left end of each span in metres.
- Magnitudes are non-negative downward intensities in N/m.
- Multiple patches may overlap; overlapping intensities are summed.
- The existing `udl_n_per_m` parameter remains supported as a full-span patch.

The direct-stiffness solver uses exact consistent nodal load integration for
each uniform patch. Internal shear, moment, slope and deflection expressions
are evaluated piecewise at load boundaries and point-load locations.

The Streamlit Continuous beam page exposes one optional partial UDL patch
per span. The Python API supports multiple patches per span.

The model assumes constant EI, rigid continuity, and vertical restraints at
all support nodes. It does not model settlement, springs, overhangs, variable
EI, shear deformation, torsion, or member design resistance.
