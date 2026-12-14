"""FacadeKit transom analysis workbench."""

from __future__ import annotations

import streamlit as st

from facadekit.beam_profile import evaluate_beam_profile
from facadekit.materials import (
    get_aluminium_extrusion_material,
    list_aluminium_extrusion_materials,
)
from facadekit.report import CalculationReport, render_pdf_report
from facadekit.section import (
    c_channel_section,
    i_section,
    rectangular_hollow_section,
    rectangular_solid_section,
)
from facadekit.transom import transom_analysis
from facadekit.ui import (
    apply_app_theme,
    render_beam_diagrams,
    render_engineering_notice,
    render_page_header,
    render_section_heading,
    render_utilization_bar,
)

st.set_page_config(page_title="FacadeKit | Transom", page_icon="🏢", layout="wide")
apply_app_theme()
render_page_header(
    "Transom analysis workbench",
    "Convert net facade wind pressure into horizontal member loads with analytical SFD/BMD "
    "diagrams, utilization bars, and PDF records.",
    "STRUCTURAL ANALYSIS / HORIZONTAL MEMBERS",
)
render_engineering_notice(
    "Simply supported elastic idealisation only. Verify glass dead-load biaxial bending, "
    "shear capacity, local buckling, and transom-to-mullion bracket connections independently."
)

render_section_heading(
    "Configure the transom",
    "Define support span, net pressure, cross-section, and serviceability criteria.",
    "01 · DESIGN INPUTS",
)

input_col, analysis_col = st.columns([0.98, 1.12], gap="large")

with input_col:
    with st.container(border=True):
        st.markdown("**PROJECT & LOADING**")
        project = st.text_input("Project name", "Transom wind check")
        default_pressure = float(st.session_state.get("fk_transom_pressure", -900.0))
        c1, c2 = st.columns(2)
        with c1:
            span = st.number_input("Transom span L (m)", min_value=0.1, value=2.4, step=0.1)
            tributary_height = st.number_input(
                "Tributary height (m)", min_value=0.01, value=1.5, step=0.1
            )
        with c2:
            pressure = st.number_input("Net pressure (Pa)", value=default_pressure, step=50.0)
            limit = st.selectbox("Deflection limit L /", [200, 250, 300, 360, 500], index=1)

    with st.container(border=True):
        st.markdown("**SECTION & MATERIAL**")
        shape = st.selectbox(
            "Section idealisation",
            ["RHS", "Solid rectangle", "I-section", "C-channel"],
        )
        s1, s2 = st.columns(2)
        with s1:
            width_mm = st.number_input("Outside width (mm)", min_value=1.0, value=80.0, step=5.0)
        with s2:
            height_mm = st.number_input("Outside depth (mm)", min_value=1.0, value=100.0, step=5.0)
        thickness_mm, flange_mm, web_mm = 4.0, 5.0, 3.5
        if shape == "RHS":
            thickness_mm = st.number_input(
                "Wall thickness (mm)", min_value=0.5, value=4.0, step=0.5
            )
        elif shape in {"I-section", "C-channel"}:
            f1, f2 = st.columns(2)
            with f1:
                flange_mm = st.number_input("Flange tf (mm)", min_value=0.5, value=5.0, step=0.5)
            with f2:
                web_mm = st.number_input("Web tw (mm)", min_value=0.5, value=3.5, step=0.5)

        records = list_aluminium_extrusion_materials()
        grades = ["Custom modulus"] + sorted({f"{r.alloy} - {r.temper}" for r in records})
        default_grade = st.session_state.get("fk_selected_alloy", "Custom modulus")
        idx = grades.index(default_grade) if default_grade in grades else 0
        chosen_grade = st.selectbox("Material quick-fill", grades, index=idx)
        ref_fy: float | None = None
        if chosen_grade != "Custom modulus":
            alloy, temper = chosen_grade.split(" - ")
            try:
                mat = get_aluminium_extrusion_material(alloy, temper, max(thickness_mm, 0.5))
                ref_fy = mat.minimum_yield_strength_mpa
                modulus_gpa = st.number_input(
                    "Elastic modulus E (GPa)",
                    min_value=0.1,
                    value=float(mat.typical_elastic_modulus_gpa or 69.0),
                    step=1.0,
                )
                st.caption(
                    f"AAC reference: {alloy}-{temper} min $f_y$ = **{ref_fy:.0f} MPa**, "
                    f"min $f_u$ = **{mat.minimum_tensile_strength_mpa:.0f} MPa**."
                )
            except ValueError as err:
                st.warning(str(err))
                modulus_gpa = st.number_input("Elastic modulus E (GPa)", min_value=0.1, value=69.0)
        else:
            modulus_gpa = st.number_input("Elastic modulus E (GPa)", min_value=0.1, value=70.0)

        check_capacity = st.checkbox(
            "Compare with user-specified allowable stress", value=ref_fy is not None
        )
        allowable = (
            st.number_input(
                "Allowable bending stress (MPa)",
                min_value=0.1,
                value=round(ref_fy / 1.5, 1) if ref_fy else 80.0,
                step=5.0,
            )
            if check_capacity
            else None
        )

try:
    w_m, h_m = width_mm / 1000.0, height_mm / 1000.0
    if shape == "RHS":
        section = rectangular_hollow_section(w_m, h_m, thickness_mm / 1000.0)
    elif shape == "I-section":
        section = i_section(w_m, h_m, flange_mm / 1000.0, web_mm / 1000.0)
    elif shape == "C-channel":
        section = c_channel_section(w_m, h_m, flange_mm / 1000.0, web_mm / 1000.0)
    else:
        section = rectangular_solid_section(w_m, h_m)

    section_modulus = min(section.section_modulus_x_top_m3, section.section_modulus_x_bottom_m3)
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
    profile = evaluate_beam_profile(
        model="simply_supported",
        span_m=span,
        elastic_modulus_pa=modulus_gpa * 1e9,
        second_moment_area_m4=section.second_moment_area_x_m4,
        udl_n_per_m=abs(result.line_load_n_per_m),
    )

    with analysis_col:
        with st.container(border=True):
            st.markdown("**LIVE STRUCTURAL RESPONSE**")
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("Line load", f"{result.line_load_n_per_m / 1000:.2f} kN/m")
            m2.metric("Max moment", f"{result.beam.max_bending_moment_nm / 1000:.2f} kN·m")
            m3.metric("Elastic stress", f"{result.bending_stress.bending_stress_mpa:.1f} MPa")
            m4.metric("Max deflection", f"{result.deflection.deflection_m * 1000:.2f} mm")

            defl_util = (
                (result.deflection.deflection_m / result.deflection.allowable_deflection_m) * 100.0
                if result.deflection.allowable_deflection_m > 0
                else 0.0
            )
            render_utilization_bar(
                f"Deflection check (L/{limit}) · {result.load_direction.title()}",
                defl_util,
                f"Actual {result.deflection.deflection_m * 1000:.2f} mm "
                f"vs allowable {result.deflection.allowable_deflection_m * 1000:.2f} mm",
                result.deflection.passes,
            )
            if allowable is not None and result.bending_stress.passes is not None:
                stress_util = (result.bending_stress.bending_stress_mpa / allowable) * 100.0
                render_utilization_bar(
                    "Bending stress check (user allowable)",
                    stress_util,
                    f"Elastic demand {result.bending_stress.bending_stress_mpa:.2f} MPa "
                    f"vs allowable {allowable:.1f} MPa",
                    result.bending_stress.passes,
                )

            render_beam_diagrams(
                profile, span, "Simply supported", abs(result.line_load_n_per_m) / 1000.0
            )

            inputs = {
                "Span": f"{span:.3f} m",
                "Net pressure": f"{pressure:.1f} Pa",
                "Tributary height": f"{tributary_height:.3f} m",
                "Section": f"{shape} {width_mm:g} × {height_mm:g} mm",
                "Elastic modulus": f"{modulus_gpa:g} GPa ({chosen_grade})",
                "Deflection criterion": f"L/{limit}",
            }
            outputs = {
                "Signed line load": f"{result.line_load_n_per_m:.2f} N/m",
                "Load direction": result.load_direction,
                "Maximum bending moment": f"{result.beam.max_bending_moment_nm:.2f} N·m",
                "Elastic bending stress": f"{result.bending_stress.bending_stress_mpa:.2f} MPa",
                "Maximum deflection": f"{result.deflection.deflection_m * 1000:.3f} mm",
                "Deflection check": f"{'Pass' if result.deflection.passes else 'Fail'} "
                f"({defl_util:.1f}%)",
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
                    "Verify material properties, biaxial dead load, and connections.",
                ),
            )
            b1, b2 = st.columns(2)
            with b1:
                st.download_button(
                    "Download calculation PDF",
                    data=render_pdf_report(report),
                    file_name="facadekit-transom-report.pdf",
                    mime="application/pdf",
                    type="primary",
                    use_container_width=True,
                )
            with b2:
                if st.button("Send to Report Studio", use_container_width=True):
                    st.session_state["fk_report_draft"] = {
                        "project_name": report.project_name,
                        "title": report.title,
                        "calculation_type": report.calculation_type,
                        "inputs": dict(report.inputs),
                        "results": dict(report.results),
                        "assumptions": list(report.assumptions),
                        "warnings": list(report.warnings),
                    }
                    st.toast("Loaded into Report Builder page.", icon="📄")

except (TypeError, ValueError, RuntimeError) as error:
    with analysis_col:
        st.error(f"Input or report error: {error}")
