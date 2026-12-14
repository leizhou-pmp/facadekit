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

1. **Independent benchmark suite:** publish hand calculations and cross-check
   cases for partial load patches, eccentric loads, support reactions and
   deflection extrema, including edge cases for load discontinuities.
2. **Aluminium section design:** add traceable alloy/temper material records,
   section classification and local buckling only after verified source data
   and edition-specific design method reviews are available.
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
