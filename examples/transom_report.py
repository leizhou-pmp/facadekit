"""Demonstrate a pressure-derived transom check and PDF calculation record.

Run from the repository root after:
    python -m pip install -e ".[pdf]"
"""
from pathlib import Path

from facadekit.load_combinations import (
    LoadCombination,
    combine_load_effects,
)
from facadekit.report import CalculationReport, render_pdf_report
from facadekit.section import rectangular_hollow_section
from facadekit.transom import transom_analysis
from facadekit.wind import (
    net_facade_pressure,
    velocity_pressure,
)


# Demonstration coefficients only. They are user inputs, not code-derived values.
q = velocity_pressure(wind_speed=40.0, air_density=1.225)
net_pressure = net_facade_pressure(
    external_velocity_pressure_pa=q,
    external_pressure_coefficient=-0.8,
    internal_velocity_pressure_pa=q,
    internal_pressure_coefficient=0.2,
)

section = rectangular_hollow_section(
    width_m=0.100,
    height_m=0.150,
    wall_thickness_m=0.005,
)
transom = transom_analysis(
    span_m=2.4,
    elastic_modulus_pa=70e9,
    second_moment_area_m4=section.second_moment_area_x_m4,
    section_modulus_m3=min(
        section.section_modulus_x_top_m3,
        section.section_modulus_x_bottom_m3,
    ),
    net_pressure_pa=net_pressure,
    tributary_height_m=1.2,
    span_to_deflection_limit=250.0,
)

# Example combination factors are intentionally explicit and project-defined.
effects = {
    "G": {"M_kNm": 0.35, "V_kN": 0.8},
    "W": {
        "M_kNm": transom.beam.max_bending_moment_nm / 1_000.0,
        "V_kN": transom.beam.max_shear_force_n / 1_000.0,
    },
}
combined = combine_load_effects(
    effects,
    LoadCombination("Illustrative project combination", {"G": 1.2, "W": 1.5}),
)

report = CalculationReport(
    title="FacadeKit transom example",
    project_name="Demonstration only",
    calculation_type="Net wind pressure to transom elastic demand",
    inputs={
        "Wind speed": "40 m/s",
        "External velocity pressure": f"{q:.1f} Pa",
        "External pressure coefficient": -0.8,
        "Internal pressure coefficient": 0.2,
        "Net facade pressure": f"{net_pressure:.1f} Pa",
        "Tributary height": "1.2 m",
        "Span": "2.4 m",
        "Section": "Idealised 100 × 150 × 5 mm RHS",
    },
    results={
        "Line load": f"{transom.line_load_n_per_m / 1_000:.3f} kN/m",
        "Load direction": transom.load_direction,
        "Maximum moment": f"{transom.beam.max_bending_moment_nm / 1_000:.3f} kN·m",
        "Elastic bending stress": f"{transom.bending_stress.bending_stress_mpa:.2f} MPa",
        "Maximum deflection": f"{transom.deflection.deflection_m * 1_000:.2f} mm",
        "Deflection check": "Pass" if transom.deflection.passes else "Fail",
        "Illustrative combined moment": f"{combined['M_kNm']:.3f} kN·m",
        "Illustrative combined shear": f"{combined['V_kN']:.3f} kN",
    },
    assumptions=(
        "Prismatic Euler-Bernoulli beam with constant EI.",
        "Simply supported transom under uniform pressure over the tributary height.",
        "RHS corner radii and extrusion-specific properties are not represented.",
    ),
    warnings=(
        "Demonstration inputs and load factors are not code-prescribed values.",
        "No AS/NZS 1170.2 pressure derivation or AS/NZS 1664 resistance check is included.",
        "Not a compliance certificate or construction-ready design.",
    ),
)

output = Path("facadekit-transom-example.pdf")
output.write_bytes(render_pdf_report(report))
print(f"Written {output.resolve()}")
