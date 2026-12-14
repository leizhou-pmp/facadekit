# Changelog

## Unreleased

- Published independent closed-form beam reference benchmarks for eccentric
  point loads, cantilevers, and two-span continuous beams.
- Added traceable alloy/temper/thickness-band properties for selected aluminium
  extrusions, with source provenance and a Streamlit lookup page.

## 0.2.0 - 2026-12-14

- Added partial-span uniform distributed loads for continuous beams using exact
  consistent element load integration.
- Added generic, engineer-defined load combinations and component-wise effect
  envelopes without hard-coded jurisdiction-specific factors.
- Added a pressure-to-line-load transom analysis wrapper.
- Added structured calculation reports and optional PDF export.
- Added Streamlit transom, load-combination and report-builder pages.
- Expanded verification tests, engineering notes and package-build CI.

## 0.1.0

- Initial Python package structure.
- Basic wind-pressure relationships and unit conversion helpers.
- Simply supported, cantilever and multi-span elastic beam analysis.
- Rectangular, RHS and composite rectangular section properties.
- Initial Streamlit interface, pytest suite and GitHub Actions CI.
