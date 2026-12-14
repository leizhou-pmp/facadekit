# Development roadmap

This roadmap distinguishes current alpha features from work that still needs
engineering research, independent verification or project-specific data.

## Available in 0.2.0

- Basic wind velocity pressure, net facade pressure, panel force and mullion line load.
- Simply supported and cantilever elastic beam models with one point load.
- Multi-span continuous Euler-Bernoulli beam analysis with full- and partial-span
  uniform distributed loads and multiple point loads.
- Geometric properties for solid rectangles, idealised RHS and non-overlapping
  composite rectangular parts.
- Pressure-derived simply supported transom demand calculations.
- Generic load-effect combinations with engineer-entered factors.
- Streamlit interfaces and structured PDF report export.

## Next engineering milestones

1. **Independent benchmark suite:** an initial reference set now covers
   eccentric point-loaded simple beams, cantilevers with internal point loads,
   and two-span continuous beams with equal and one-sided UDL. The published
   cases include hand-derived reactions, support moments, and deflection
   extrema. Further independent partial-patch benchmarks and discontinuity
   edge cases remain open.
2. **Aluminium section design:** an initial traceable alloy/temper/thickness
   material-property lookup is available for selected extrusions. Structural
   plate-element classification, local buckling and member resistance remain
   open and require licensed AS/NZS 1664.1 method review plus independent
   validation.
3. **Wind standards adapters:** implement selected AS/NZS 1170.2 procedures only
   with explicit edition, clauses, geographic inputs, terrain/exposure,
   pressure zones and independent benchmark cases.
4. **Member and connection design:** add transom/mullion load paths, fastener,
   bracket and connection checks with clearly identified limit states.
5. **Design documentation:** connect input records, calculation provenance,
   reviewer comments and report revision IDs to produce auditable project records.

## Deliberate exclusions until validated

FacadeKit does not currently claim compliance with AS/NZS 1170.2, AS/NZS 1664
or any other standard. It does not determine design wind speed, pressure
coefficients, aluminium design capacity, local buckling, torsional/warping
properties, connection capacity or construction suitability.

A feature moves from roadmap to supported only after its theory, scope, reference
basis, independent verification cases, automated tests and limitations are
documented. A green CI result is necessary for software quality but is not
engineering certification.
