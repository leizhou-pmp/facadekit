"""Streamlit page for the FacadeKit transom calculator."""
import streamlit as st

from facadekit.report import CalculationReport, render_pdf_report
from facadekit.section import rectangular_hollow_section, rectangular_solid_section
from facadekit.transom import transom_analysis
from facadekit.ui import (
    apply_app_theme,
    render_beam_visual,
    render_page_header,
    render_section_heading,
)

st.set_page_config(page_title="FacadeKit | Transom", page_icon="🏢", layout="wide")
apply_app_theme()
render_page_header(
    "Transom analysis",
    "Convert facade pressure into transom line load, then review elastic member response.",
    "HORIZONTAL MEMBER DESIGN",
)
render_section_heading(
    "Analysis inputs",
    "Define project, loading, material stiffness and the section idealisation.",
    "01 · INPUTS",
)

with st.container(border=True):
    st.markdown("**Transom inputs**")
    left, right = st.columns(2)
    with left:
        project = st.text_input("Project name", "Example project")
        span = st.number_input("Transom span (m)", min_value=0.1, value=2.4, step=0.1)
        pressure = st.number_input("Net facade pressure (Pa)", value=-900.0, step=50.0)
        tributary_height = st.number_input(
            "Tributary height (m)", min_value=0.01, value=1.5, step=0.1
        )
        modulus_gpa = st.number_input("Elastic modulus (GPa)", min_value=0.001, value=70.0)
    with right:
        shape = st.selectbox("Section idealisation", ["RHS", "Solid rectangle"])
        width_mm = st.number_input("Outside width (mm)", min_value=1.0, value=80.0)
        height_mm = st.number_input("Outside height (mm)", min_value=1.0, value=100.0)
        thickness_mm = 4.0
        if shape == "RHS":
            thickness_mm = st.number_input("Wall thickness (mm)", min_value=0.5, value=4.0)
        limit = st.selectbox("Deflection limit", [200, 250, 300, 360, 500], index=1)
        check_capacity = st.checkbox("Compare with a user-specified allowable stress")
        allowable = None
        if check_capacity:
            allowable = st.number_input(
                "Allowable bending stress (MPa)", min_value=0.1, value=80.0
            )


try:
    if shape == "RHS":
        section = rectangular_hollow_section(
            width_mm / 1000, height_mm / 1000, thickness_mm / 1000
        )
    else:
        section = rectangular_solid_section(width_mm / 1000, height_mm / 1000)
    section_modulus = min(
        section.section_modulus_x_top_m3, section.section_modulus_x_bottom_m3
    )
    result = transom_analysis(
        span_m=span,
        elastic_modulus_pa=modulus_gpa * 1e9,
        second_moment_area_m4=section.second_moment_area_x_m4,
        section_modulus_m3=section_modulus,
        net_pressure_pa=pressure,
        tributary_height_m=tributary_height,
        span_to_deflection_limit=float(limit),
        allowable_bending_stress_mpa=allowable,
    )
    st.divider()
    a, b, c, d = st.columns(4)
    a.metric("Line load", f"{result.line_load_n_per_m / 1000:.3f} kN/m")
    b.metric("Maximum moment", f"{result.beam.max_bending_moment_nm / 1000:.3f} kN·m")
    c.metric("Elastic stress", f"{result.bending_stress.bending_stress_mpa:.2f} MPa")
    d.metric("Deflection", f"{result.deflection.deflection_m * 1000:.2f} mm")
    render_beam_visual(
        span,
        "Simply supported",
        result.deflection.deflection_m * 1_000.0,
        abs(result.line_load_n_per_m) / 1_000.0,
    )
    st.caption(f"Load direction: {result.load_direction}. Response values are magnitudes.")
    st.info(
        "Simply supported elastic beam idealisation only. No code pressure derivation, "
        "alloy/temper resistance, local buckling or connection check is included."
    )
    inputs = {
        "Span": f"{span:.3f} m",
        "Net pressure": f"{pressure:.1f} Pa",
        "Tributary height": f"{tributary_height:.3f} m",
        "Section": f"{shape} {width_mm:g} × {height_mm:g} mm",
        "Elastic modulus": f"{modulus_gpa:g} GPa",
        "Deflection criterion": f"L/{limit}",
    }
    outputs = {
        "Signed line load": f"{result.line_load_n_per_m:.2f} N/m",
        "Load direction": result.load_direction,
        "Maximum bending moment": f"{result.beam.max_bending_moment_nm:.2f} N·m",
        "Elastic bending stress": f"{result.bending_stress.bending_stress_mpa:.2f} MPa",
        "Maximum deflection": f"{result.deflection.deflection_m * 1000:.3f} mm",
        "Deflection check": "Pass" if result.deflection.passes else "Fail",
    }
    if allowable is not None:
        outputs["User-defined stress check"] = (
            "Pass" if result.bending_stress.passes else "Fail"
        )
    report = CalculationReport(
        title="FacadeKit transom calculation",
        project_name=project,
        calculation_type="Simply supported transom under pressure-derived UDL",
        inputs=inputs,
        results=outputs,
        assumptions=(
            "Prismatic Euler-Bernoulli beam with constant EI.",
            "Simply supported at both ends.",
            "Uniform pressure over the entered tributary height.",
        ),
        warnings=(
            "Not a code compliance certificate or construction-ready design.",
            "Verify material properties, design criteria, load combinations and connections.",
        ),
    )
    st.download_button(
        "Download calculation report (PDF)",
        data=render_pdf_report(report),
        file_name="facadekit-transom-report.pdf",
        mime="application/pdf",
    )
except (TypeError, ValueError, RuntimeError) as error:
    st.error(f"Input or report error: {error}")
