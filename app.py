"""Streamlit workbench for FacadeKit's facade engineering calculation modules.

Run with:
    python -m pip install -e ".[app,pdf]"
    streamlit run app.py
"""

from __future__ import annotations

import importlib
import sys
from pathlib import Path

import streamlit as st

import facadekit
import facadekit.beam
import facadekit.beam_profile
import facadekit.materials
import facadekit.report
import facadekit.section
import facadekit.ui
import facadekit.wind

_SRC_DIR = str(Path(__file__).resolve().parent / "src")
if not hasattr(facadekit.section, "i_section") or not hasattr(
    facadekit.ui, "render_beam_diagrams"
):
    if _SRC_DIR in sys.path:
        sys.path.remove(_SRC_DIR)
    sys.path.insert(0, _SRC_DIR)
    for _mod_name in [
        name for name in sys.modules if name == "facadekit" or name.startswith("facadekit.")
    ]:
        sys.modules.pop(_mod_name, None)
    importlib.invalidate_caches()
    facadekit = importlib.import_module("facadekit")
    facadekit.beam = importlib.import_module("facadekit.beam")
    facadekit.beam_profile = importlib.import_module("facadekit.beam_profile")
    facadekit.materials = importlib.import_module("facadekit.materials")
    facadekit.report = importlib.import_module("facadekit.report")
    facadekit.section = importlib.import_module("facadekit.section")
    facadekit.ui = importlib.import_module("facadekit.ui")
    facadekit.wind = importlib.import_module("facadekit.wind")

BeamDistributedLoad = facadekit.beam.BeamDistributedLoad
BeamPointLoad = facadekit.beam.BeamPointLoad
cantilever_beam = facadekit.beam.cantilever_beam
check_bending_stress = facadekit.beam.check_bending_stress
check_deflection = facadekit.beam.check_deflection
continuous_beam = facadekit.beam.continuous_beam
simply_supported_beam = facadekit.beam.simply_supported_beam
evaluate_beam_profile = facadekit.beam_profile.evaluate_beam_profile
get_aluminium_extrusion_material = facadekit.materials.get_aluminium_extrusion_material
list_aluminium_extrusion_materials = facadekit.materials.list_aluminium_extrusion_materials
CalculationReport = facadekit.report.CalculationReport
render_pdf_report = facadekit.report.render_pdf_report
c_channel_section = facadekit.section.c_channel_section
i_section = facadekit.section.i_section
linear_mass_kg_per_m = facadekit.section.linear_mass_kg_per_m
rectangular_hollow_section = facadekit.section.rectangular_hollow_section
rectangular_solid_section = facadekit.section.rectangular_solid_section
apply_app_theme = facadekit.ui.apply_app_theme
render_beam_diagrams = facadekit.ui.render_beam_diagrams
render_continuous_beam_visual = facadekit.ui.render_continuous_beam_visual
render_engineering_notice = facadekit.ui.render_engineering_notice
render_page_header = facadekit.ui.render_page_header
render_section_heading = facadekit.ui.render_section_heading
render_section_visual = facadekit.ui.render_section_visual
render_utilization_bar = facadekit.ui.render_utilization_bar
render_wind_facade_visual = facadekit.ui.render_wind_facade_visual
mullion_line_load_kN_per_m = facadekit.wind.mullion_line_load_kN_per_m
net_facade_pressure = facadekit.wind.net_facade_pressure
panel_resultant_force_kN = facadekit.wind.panel_resultant_force_kN
velocity_pressure = facadekit.wind.velocity_pressure

SECTION_SHAPES = [
    "Rectangular hollow section (RHS)",
    "Solid rectangle",
    "I-section",
    "C-channel",
]

SECTION_PRESETS: dict[str, tuple[str, float, float, float, float, float]] = {
    "Custom dimensions": ("Rectangular hollow section (RHS)", 100.0, 200.0, 5.0, 6.0, 4.0),
    "Mullion RHS 50 × 150 × 3.0": ("Rectangular hollow section (RHS)", 50.0, 150.0, 3.0, 3.0, 3.0),
    "Mullion RHS 60 × 180 × 3.5": ("Rectangular hollow section (RHS)", 60.0, 180.0, 3.5, 3.5, 3.5),
    "Mullion RHS 65 × 200 × 4.0": ("Rectangular hollow section (RHS)", 65.0, 200.0, 4.0, 4.0, 4.0),
    "Mullion RHS 75 × 225 × 4.5": ("Rectangular hollow section (RHS)", 75.0, 225.0, 4.5, 4.5, 4.5),
    "Steel I-stiffener 80 × 160 (tf 8, tw 6)": ("I-section", 80.0, 160.0, 6.0, 8.0, 6.0),
    "Subframe C-channel 50 × 120 (tf 5, tw 4)": ("C-channel", 50.0, 120.0, 4.0, 5.0, 4.0),
}

st.set_page_config(page_title="FacadeKit", page_icon="🏢", layout="wide")
apply_app_theme()
render_page_header(
    "FacadeKit",
    "Precision facade engineering workbench for wind actions, member analysis, "
    "section properties, and traceable PDF calculation records.",
    "FACADE ENGINEERING WORKBENCH · V0.2",
)
render_engineering_notice(
    "Engineering aid only. Independently verify inputs, load cases, section and "
    "material properties, design criteria and applicable standards. "
    "FacadeKit does not claim code compliance."
)


def build_section(
    shape: str,
    width_mm: float,
    height_mm: float,
    thickness_mm: float,
    flange_mm: float = 6.0,
    web_mm: float = 4.0,
):
    """Build one of the idealised cross-sections supported by the workbench."""
    w = width_mm / 1_000.0
    h = height_mm / 1_000.0
    if shape == "Rectangular hollow section (RHS)":
        return rectangular_hollow_section(w, h, thickness_mm / 1_000.0)
    if shape == "I-section":
        return i_section(w, h, flange_mm / 1_000.0, web_mm / 1_000.0)
    if shape == "C-channel":
        return c_channel_section(w, h, flange_mm / 1_000.0, web_mm / 1_000.0)
    return rectangular_solid_section(w, h)


def send_to_report_studio(report: CalculationReport) -> None:
    """Store a structured report payload in session state for Report Builder."""
    st.session_state["fk_report_draft"] = {
        "project_name": report.project_name,
        "title": report.title,
        "calculation_type": report.calculation_type,
        "inputs": dict(report.inputs),
        "results": dict(report.results),
        "assumptions": list(report.assumptions),
        "warnings": list(report.warnings),
    }


def section_input_controls(
    prefix: str,
    default_w: float = 100.0,
    default_h: float = 200.0,
    default_t: float = 5.0,
) -> tuple[str, float, float, float, float, float]:
    """Render shape selector + optional facade preset and return geometry in mm."""
    preset = st.selectbox(
        "Profile preset",
        list(SECTION_PRESETS.keys()),
        key=f"{prefix}_preset",
    )
    if preset != "Custom dimensions":
        p_shape, p_w, p_h, p_t, p_tf, p_tw = SECTION_PRESETS[preset]
        st.caption(
            f"Preset active: **{p_shape}** ({p_w:g} × {p_h:g} mm). "
            "Switch to *Custom dimensions* to edit freely."
        )
        return p_shape, p_w, p_h, p_t, p_tf, p_tw

    shape = st.selectbox("Section type", SECTION_SHAPES, key=f"{prefix}_shape")
    c1, c2 = st.columns(2)
    with c1:
        width_mm = st.number_input(
            "Outside width (mm)", min_value=1.0, value=default_w, step=5.0, key=f"{prefix}_w"
        )
    with c2:
        height_mm = st.number_input(
            "Outside height (mm)", min_value=1.0, value=default_h, step=5.0, key=f"{prefix}_h"
        )
    thickness_mm, flange_mm, web_mm = default_t, 6.0, 4.0
    if shape == "Rectangular hollow section (RHS)":
        thickness_mm = st.number_input(
            "Wall thickness (mm)", min_value=0.5, value=default_t, step=0.5, key=f"{prefix}_t"
        )
    elif shape in {"I-section", "C-channel"}:
        fc1, fc2 = st.columns(2)
        with fc1:
            flange_mm = st.number_input(
                "Flange thickness tf (mm)", min_value=0.5, value=6.0, step=0.5, key=f"{prefix}_tf"
            )
        with fc2:
            web_mm = st.number_input(
                "Web thickness tw (mm)", min_value=0.5, value=4.0, step=0.5, key=f"{prefix}_tw"
            )
    return shape, width_mm, height_mm, thickness_mm, flange_mm, web_mm


def aluminium_quick_selector(prefix: str, wall_mm: float) -> tuple[float, float | None, str]:
    """Optional aluminium alloy quick-fill returning (E_gpa, ref_fy_mpa, label)."""
    records = list_aluminium_extrusion_materials()
    grades = ["Custom elastic modulus"] + sorted({f"{r.alloy} - {r.temper}" for r in records})
    default_grade = st.session_state.get("fk_selected_alloy", "Custom elastic modulus")
    default_idx = grades.index(default_grade) if default_grade in grades else 0
    chosen = st.selectbox("Material quick-fill", grades, index=default_idx, key=f"{prefix}_mat")
    if chosen == "Custom elastic modulus":
        e_gpa = st.number_input(
            "Elastic modulus E (GPa)", min_value=0.1, value=70.0, step=1.0, key=f"{prefix}_E"
        )
        return float(e_gpa), None, f"Custom (E = {e_gpa:g} GPa)"

    alloy, temper = chosen.split(" - ")
    try:
        mat = get_aluminium_extrusion_material(alloy, temper, max(wall_mm, 0.5))
        e_default = mat.typical_elastic_modulus_gpa or 69.0
        e_gpa = st.number_input(
            "Elastic modulus E (GPa)",
            min_value=0.1,
            value=float(e_default),
            step=1.0,
            key=f"{prefix}_E_mat_{alloy}_{temper}",
        )
        st.caption(
            f"AAC Dec 2023 reference for {alloy}-{temper} @ {wall_mm:g} mm: "
            f"min yield $f_y$ = **{mat.minimum_yield_strength_mpa:.0f} MPa**, "
            f"min tensile $f_u$ = **{mat.minimum_tensile_strength_mpa:.0f} MPa**."
        )
        return float(e_gpa), float(mat.minimum_yield_strength_mpa), f"Aluminium {alloy}-{temper}"
    except ValueError as err:
        st.warning(str(err))
        e_gpa = st.number_input(
            "Elastic modulus E (GPa)", min_value=0.1, value=69.0, step=1.0, key=f"{prefix}_E_fb"
        )
        return float(e_gpa), None, f"Aluminium {alloy}-{temper}"


module_options = [
    ("01", "Wind pressure", "module_wind_pressure"),
    ("02", "Mullion beam", "module_mullion_beam"),
    ("03", "Continuous beam", "module_continuous_beam"),
    ("04", "Section properties", "module_section_properties"),
]
if "active_calculation_module" not in st.session_state:
    st.session_state["active_calculation_module"] = "Wind pressure"

nav_cols = st.columns(4, gap="small")
for col, (number, label, key) in zip(nav_cols, module_options, strict=True):
    with col:
        is_active = st.session_state["active_calculation_module"] == label
        if st.button(
            f"{number} · {label}",
            key=key,
            type="primary" if is_active else "secondary",
            use_container_width=True,
        ):
            st.session_state["active_calculation_module"] = label
            st.rerun()

active_module = st.session_state["active_calculation_module"]

# =============================================================================
# 01 · WIND PRESSURE
# =============================================================================
if active_module == "Wind pressure":
    render_section_heading(
        "Wind pressure and facade load effects",
        "Convert design wind speed and pressure coefficients into panel forces and line loads.",
        "01 · WIND ACTIONS",
    )
    in_col, out_col = st.columns([1.0, 1.1], gap="large")
    with in_col:
        with st.container(border=True):
            st.markdown("**Aerodynamic & geometry inputs**")
            project_name = st.text_input("Project name", "Facade wind check", key="wind_proj")
            w1, w2 = st.columns(2)
            with w1:
                speed = st.number_input("Wind speed V (m/s)", min_value=0.0, value=40.0, step=1.0)
                density = st.number_input(
                    "Air density ρ (kg/m³)",
                    min_value=0.001,
                    value=1.225,
                    step=0.025,
                    format="%.3f",
                )
                cpe = st.number_input("External coeff, Cpe", value=-0.8, step=0.1)
                panel_area = st.number_input(
                    "Panel area (m²)", min_value=0.001, value=3.6, step=0.1
                )
            with w2:
                q_external = velocity_pressure(speed, density)
                q_internal_kpa = st.number_input(
                    "Internal ref pressure (kPa)",
                    min_value=0.0,
                    value=round(q_external / 1_000.0, 3),
                    step=0.1,
                )
                cpi = st.number_input("Internal coeff, Cpi", value=0.2, step=0.1)
                tributary_width = st.number_input(
                    "Mullion tributary width (m)", min_value=0.001, value=1.5, step=0.1
                )
                st.metric("Velocity pressure q", f"{q_external:,.1f} Pa")

    pressure = net_facade_pressure(
        external_velocity_pressure_pa=q_external,
        external_pressure_coefficient=cpe,
        internal_velocity_pressure_pa=q_internal_kpa * 1_000.0,
        internal_pressure_coefficient=cpi,
    )
    force = panel_resultant_force_kN(pressure, panel_area)
    line_load = mullion_line_load_kN_per_m(pressure, tributary_width)

    with out_col:
        with st.container(border=True):
            st.markdown("**Calculated facade actions**")
            m1, m2, m3 = st.columns(3)
            m1.metric("Net pressure", f"{pressure:,.1f} Pa", delta=f"{pressure / 1_000:.3f} kPa")
            m2.metric("Panel resultant", f"{force:,.3f} kN")
            m3.metric("Mullion line load", f"{line_load:,.3f} kN/m")
            render_wind_facade_visual(pressure, tributary_width, line_load)

            wind_report = CalculationReport(
                title="Facade wind pressure calculation",
                project_name=project_name,
                calculation_type="Velocity pressure & net facade action",
                inputs={
                    "Wind speed": f"{speed:.2f} m/s",
                    "Air density": f"{density:.3f} kg/m³",
                    "Cpe / Cpi": f"{cpe:+.2f} / {cpi:+.2f}",
                    "Internal ref pressure": f"{q_internal_kpa:.3f} kPa",
                    "Panel area": f"{panel_area:.2f} m²",
                    "Tributary width": f"{tributary_width:.2f} m",
                },
                results={
                    "External velocity pressure": f"{q_external:,.1f} Pa",
                    "Net facade pressure": f"{pressure:,.1f} Pa ({pressure / 1_000:.3f} kPa)",
                    "Panel resultant force": f"{force:,.3f} kN",
                    "Mullion line load": f"{line_load:,.3f} kN/m",
                },
                assumptions=(
                    "q = 0.5 * rho * V^2; p_net = q_e * Cpe - q_i * Cpi.",
                    "Positive net pressure acts inward; negative acts outward (suction).",
                ),
                warnings=(
                    "Coefficients and wind speeds are user-supplied, not code-derived.",
                ),
            )
            a1, a2, a3 = st.columns(3)
            with a1:
                if st.button("Send UDL → Mullion", type="primary", use_container_width=True):
                    st.session_state["fk_mullion_udl"] = round(abs(line_load), 3)
                    st.session_state["active_calculation_module"] = "Mullion beam"
                    st.rerun()
            with a2:
                if st.button("Send pressure → Transom", use_container_width=True):
                    st.session_state["fk_transom_pressure"] = round(float(pressure), 1)
                    st.toast("Saved net pressure for the Transom page.", icon="✅")
            with a3:
                st.download_button(
                    "Download PDF",
                    data=render_pdf_report(wind_report),
                    file_name="facadekit-wind-report.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                )

# =============================================================================
# 02 · MULLION BEAM
# =============================================================================
elif active_module == "Mullion beam":
    render_section_heading(
        "Elastic mullion beam workbench",
        "Analyse simply supported or cantilever mullions with live SFD, BMD, deflection curves, "
        "utilization gauges, and PDF calculation records.",
        "02 · MEMBER ANALYSIS",
    )
    in_col, out_col = st.columns([0.98, 1.12], gap="large")
    with in_col:
        with st.container(border=True):
            st.markdown("**01 · Geometry & support**")
            mullion_project = st.text_input("Project name", "Facade mullion check", key="mul_proj")
            g1, g2 = st.columns(2)
            with g1:
                model = st.selectbox("Support model", ["Simply supported", "Cantilever"])
            with g2:
                span = st.number_input("Span L (m)", min_value=0.1, value=3.6, step=0.1)

        with st.container(border=True):
            st.markdown("**02 · Cross-section & material**")
            shape, width_mm, height_mm, thickness_mm, flange_mm, web_mm = section_input_controls(
                "mul", 100.0, 200.0, 5.0
            )
            eff_wall = thickness_mm if shape == "Rectangular hollow section (RHS)" else web_mm
            elastic_modulus_gpa, ref_fy, mat_label = aluminium_quick_selector("mul", eff_wall)

        with st.container(border=True):
            st.markdown("**03 · Loads & serviceability**")
            default_udl = float(st.session_state.get("fk_mullion_udl", 1.47))
            l1, l2 = st.columns(2)
            with l1:
                udl_kn_m = st.number_input(
                    "Full-span UDL (kN/m)", min_value=0.0, value=default_udl, step=0.1
                )
                point_load_kn = st.number_input(
                    "Point load P (kN)", min_value=0.0, value=0.0, step=0.5
                )
            with l2:
                point_load_position = st.number_input(
                    "Point load position a (m)",
                    min_value=0.0,
                    max_value=float(span),
                    value=float(span / 2.0 if model == "Simply supported" else span),
                    step=0.1,
                )
                limit_ratio = st.selectbox(
                    "Deflection limit L /", [200, 250, 300, 360, 500], index=1
                )

            allow_default = round(ref_fy / 1.5, 1) if ref_fy else 80.0
            use_allow_stress = st.checkbox(
                "Check bending stress against allowable limit", value=ref_fy is not None
            )
            allowable_mpa = (
                st.number_input(
                    "User allowable bending stress (MPa)",
                    min_value=1.0,
                    value=float(allow_default),
                    step=5.0,
                )
                if use_allow_stress
                else None
            )

    with out_col:
        try:
            section = build_section(shape, width_mm, height_mm, thickness_mm, flange_mm, web_mm)
            model_key = "simply_supported" if model == "Simply supported" else "cantilever"
            if model == "Simply supported":
                beam = simply_supported_beam(
                    span_m=span,
                    elastic_modulus_pa=elastic_modulus_gpa * 1e9,
                    second_moment_area_m4=section.second_moment_area_x_m4,
                    udl_n_per_m=udl_kn_m * 1_000.0,
                    midspan_point_load_n=point_load_kn * 1_000.0,
                    point_load_position_m=point_load_position,
                )
            else:
                beam = cantilever_beam(
                    span_m=span,
                    elastic_modulus_pa=elastic_modulus_gpa * 1e9,
                    second_moment_area_m4=section.second_moment_area_x_m4,
                    udl_n_per_m=udl_kn_m * 1_000.0,
                    tip_point_load_n=point_load_kn * 1_000.0,
                    point_load_position_m=point_load_position,
                )

            section_modulus = min(
                section.section_modulus_x_top_m3,
                section.section_modulus_x_bottom_m3,
            )
            stress = check_bending_stress(beam, section_modulus, allowable_mpa)
            deflection = check_deflection(beam, float(limit_ratio))
            profile = evaluate_beam_profile(
                model=model_key,
                span_m=span,
                elastic_modulus_pa=elastic_modulus_gpa * 1e9,
                second_moment_area_m4=section.second_moment_area_x_m4,
                udl_n_per_m=udl_kn_m * 1_000.0,
                point_load_n=point_load_kn * 1_000.0,
                point_load_position_m=point_load_position,
            )

            with st.container(border=True):
                st.markdown("**Live structural response**")
                r1, r2, r3, r4 = st.columns(4)
                r1.metric("Max shear V", f"{beam.max_shear_force_n / 1_000:.2f} kN")
                r2.metric("Max moment M", f"{beam.max_bending_moment_nm / 1_000:.2f} kN·m")
                r3.metric("Max deflection δ", f"{beam.max_deflection_m * 1_000:.2f} mm")
                r4.metric("Bending stress σ", f"{stress.bending_stress_mpa:.1f} MPa")

                defl_util = (
                    (deflection.deflection_m / deflection.allowable_deflection_m) * 100.0
                    if deflection.allowable_deflection_m > 0
                    else 0.0
                )
                actual_ratio_txt = (
                    f"L/{deflection.actual_span_to_deflection_ratio:,.0f}"
                    if deflection.actual_span_to_deflection_ratio is not None
                    else "∞"
                )
                render_utilization_bar(
                    f"Serviceability deflection (limit L/{limit_ratio})",
                    defl_util,
                    f"Actual {deflection.deflection_m * 1_000:.2f} mm ({actual_ratio_txt}) "
                    f"vs allowable {deflection.allowable_deflection_m * 1_000:.2f} mm",
                    deflection.passes,
                )
                if allowable_mpa is not None and stress.passes is not None:
                    stress_util = (stress.bending_stress_mpa / allowable_mpa) * 100.0
                    render_utilization_bar(
                        "User-defined bending stress check",
                        stress_util,
                        f"Elastic demand {stress.bending_stress_mpa:.2f} MPa "
                        f"vs allowable {allowable_mpa:.1f} MPa ({mat_label})",
                        stress.passes,
                    )

                render_beam_diagrams(
                    profile, span, model, udl_kn_m, point_load_kn, point_load_position
                )

                mul_report = CalculationReport(
                    title=f"Mullion beam calculation ({model})",
                    project_name=mullion_project,
                    calculation_type=f"{model} elastic mullion beam",
                    inputs={
                        "Support model": model,
                        "Span": f"{span:.3f} m",
                        "Section": f"{shape} ({width_mm:g} × {height_mm:g} mm)",
                        "Ix": f"{section.second_moment_area_x_m4 * 1e12:,.1f} mm⁴",
                        "Sx (min)": f"{section_modulus * 1e9:,.1f} mm³",
                        "Material / E": f"{mat_label} ({elastic_modulus_gpa:g} GPa)",
                        "UDL / Point load": f"{udl_kn_m:.3f} kN/m · {point_load_kn:.2f} kN",
                        "Deflection limit": f"L/{limit_ratio}",
                    },
                    results={
                        "Maximum shear": f"{beam.max_shear_force_n / 1_000:.3f} kN",
                        "Maximum bending moment": f"{beam.max_bending_moment_nm / 1_000:.3f} kN·m",
                        "Maximum moment location": f"{beam.max_bending_moment_location_m:.2f} m",
                        "Maximum deflection": f"{beam.max_deflection_m * 1_000:.2f} mm",
                        "Deflection check": (
                            f"{'PASS' if deflection.passes else 'FAIL'} ({defl_util:.1f}%)"
                        ),
                        "Elastic bending stress": f"{stress.bending_stress_mpa:.2f} MPa",
                    },
                    assumptions=(
                        "Prismatic, linearly elastic Euler-Bernoulli beam with constant EI.",
                        "Loads entered as downward magnitudes; inward/outward analysed separately.",
                    ),
                    warnings=(
                        "Elastic demand only; verify local buckling, shear, lateral-torsional "
                        "buckling, and connections independently.",
                    ),
                )
                b1, b2 = st.columns(2)
                with b1:
                    st.download_button(
                        "Download PDF report",
                        data=render_pdf_report(mul_report),
                        file_name="facadekit-mullion-report.pdf",
                        mime="application/pdf",
                        type="primary",
                        use_container_width=True,
                    )
                with b2:
                    if st.button("Send to Report Studio", use_container_width=True):
                        send_to_report_studio(mul_report)
                        st.toast("Loaded into Report Builder page.", icon="📄")
        except (TypeError, ValueError) as error:
            st.error(f"Input error: {error}")

# =============================================================================
# 03 · CONTINUOUS BEAM
# =============================================================================
elif active_module == "Continuous beam":
    render_section_heading(
        "Multi-span continuous mullion workbench",
        "Analyse support reactions and elastic span envelopes across 2 to 5 continuous spans.",
        "03 · CONTINUOUS SYSTEMS",
    )
    with st.container(border=True):
        st.markdown("**Member properties & span count**")
        c_left, c_right = st.columns([1.0, 1.0], gap="large")
        with c_left:
            cont_project = st.text_input("Project name", "Continuous mullion check", key="c_proj")
            span_count = st.number_input("Number of spans", min_value=2, max_value=5, value=2)
            continuous_deflection_limit = st.selectbox(
                "Deflection limit L /", [200, 250, 300, 360, 500], index=1, key="cont_dlim"
            )
            continuous_modulus_gpa, _, cont_mat_label = aluminium_quick_selector("cont", 5.0)
        with c_right:
            c_shape, c_w, c_h, c_t, c_tf, c_tw = section_input_controls("cont", 100.0, 200.0, 5.0)

        st.markdown("**Span loading**")
        span_lengths: list[float] = []
        span_udls: list[float] = []
        point_loads: list[list[BeamPointLoad]] = []
        partial_loads: list[list[BeamDistributedLoad]] = []
        span_columns = st.columns(int(span_count))
        for index, column in enumerate(span_columns):
            with column:
                st.markdown(f"**Span {index + 1}**")
                span_length = st.number_input(
                    "Length (m)", min_value=0.1, value=4.0, step=0.1, key=f"c_len_{index}"
                )
                udl = st.number_input(
                    "Full UDL (kN/m)", min_value=0.0, value=1.0, step=0.1, key=f"c_udl_{index}"
                )
                span_partial: list[BeamDistributedLoad] = []
                if st.checkbox("Partial UDL", value=False, key=f"c_part_en_{index}"):
                    p_start = st.number_input(
                        "Start (m)",
                        min_value=0.0,
                        value=float(span_length * 0.25),
                        step=0.1,
                        key=f"c_ps_{index}",
                    )
                    p_end = st.number_input(
                        "End (m)",
                        min_value=0.0,
                        value=float(span_length * 0.75),
                        step=0.1,
                        key=f"c_pe_{index}",
                    )
                    p_val = st.number_input(
                        "Intensity (kN/m)", min_value=0.0, value=1.0, step=0.1, key=f"c_pv_{index}"
                    )
                    if p_val > 0.0 and p_end > p_start:
                        span_partial.append(
                            BeamDistributedLoad(float(p_start), float(p_end), float(p_val) * 1000.0)
                        )
                    elif p_val > 0.0:
                        st.warning("End must exceed start.")
                pt = st.number_input(
                    "Point load (kN)", min_value=0.0, value=0.0, step=0.5, key=f"c_pt_{index}"
                )
                pt_pos = st.number_input(
                    "Point pos (m)",
                    min_value=0.0,
                    max_value=float(span_length),
                    value=float(span_length / 2.0),
                    step=0.1,
                    key=f"c_ptp_{index}",
                )
                span_lengths.append(float(span_length))
                span_udls.append(float(udl) * 1_000.0)
                partial_loads.append(span_partial)
                point_loads.append(
                    [BeamPointLoad(float(pt_pos), float(pt) * 1_000.0)] if pt > 0.0 else []
                )

    try:
        c_sec = build_section(c_shape, c_w, c_h, c_t, c_tf, c_tw)
        result = continuous_beam(
            span_lengths_m=span_lengths,
            elastic_modulus_pa=continuous_modulus_gpa * 1e9,
            second_moment_area_m4=c_sec.second_moment_area_x_m4,
            udl_n_per_m=span_udls,
            point_loads_by_span=point_loads,
            distributed_loads_by_span=partial_loads,
        )
        with st.container(border=True):
            st.markdown("**Support reactions (positive upward)**")
            r_cols = st.columns(len(result.support_reactions_n))
            for idx, (col, rx) in enumerate(zip(r_cols, result.support_reactions_n, strict=True)):
                col.metric(f"Support S{idx + 1}", f"{rx / 1_000:.2f} kN")

            section_modulus = min(c_sec.section_modulus_x_top_m3, c_sec.section_modulus_x_bottom_m3)
            rows = []
            max_defl_mm = 0.0
            for idx, sp in enumerate(result.spans):
                st_chk = check_bending_stress(sp, section_modulus)
                df_chk = check_deflection(sp, float(continuous_deflection_limit))
                max_defl_mm = max(max_defl_mm, sp.max_deflection_m * 1_000.0)
                rows.append(
                    {
                        "Span": f"Span {idx + 1} ({sp.span_m:g} m)",
                        "Peak shear (kN)": round(sp.max_shear_force_n / 1_000, 3),
                        "Peak moment (kN·m)": round(sp.max_bending_moment_nm / 1_000, 3),
                        "Moment loc (m)": round(sp.max_bending_moment_location_m, 2),
                        "Max deflection (mm)": round(sp.max_deflection_m * 1_000, 2),
                        "Elastic stress (MPa)": round(st_chk.bending_stress_mpa, 2),
                        f"L/{continuous_deflection_limit}": "PASS" if df_chk.passes else "FAIL",
                    }
                )
            st.markdown("**Span-by-span envelope**")
            st.dataframe(rows, use_container_width=True, hide_index=True)
            render_continuous_beam_visual(len(result.spans), max_defl_mm)

            cont_report = CalculationReport(
                title=f"{len(result.spans)}-span continuous mullion calculation",
                project_name=cont_project,
                calculation_type="Multi-span Euler-Bernoulli continuous beam",
                inputs={
                    "Spans": ", ".join(f"{L:g} m" for L in span_lengths),
                    "Section": f"{c_shape} ({c_w:g} × {c_h:g} mm)",
                    "Material / E": f"{cont_mat_label} ({continuous_modulus_gpa:g} GPa)",
                    "Total applied load": f"{result.total_applied_load_n / 1_000:.3f} kN",
                    "Deflection limit": f"L/{continuous_deflection_limit}",
                },
                results={
                    **{
                        f"Support S{i + 1} reaction": f"{r / 1_000:.3f} kN"
                        for i, r in enumerate(result.support_reactions_n)
                    },
                    "Peak span deflection": f"{max_defl_mm:.2f} mm",
                },
                assumptions=(
                    "Constant EI across all spans; pin supports allow continuous rotation.",
                ),
                warnings=(
                    "Elastic analysis only; verify negative moment buckling and splice details.",
                ),
            )
            cb1, cb2 = st.columns(2)
            with cb1:
                st.download_button(
                    "Download PDF report",
                    data=render_pdf_report(cont_report),
                    file_name="facadekit-continuous-beam-report.pdf",
                    mime="application/pdf",
                    type="primary",
                    use_container_width=True,
                )
            with cb2:
                if st.button("Send to Report Studio", use_container_width=True):
                    send_to_report_studio(cont_report)
                    st.toast("Loaded into Report Builder page.", icon="📄")
    except (TypeError, ValueError) as error:
        st.error(f"Input error: {error}")

# =============================================================================
# 04 · SECTION PROPERTIES
# =============================================================================
elif active_module == "Section properties":
    render_section_heading(
        "Geometric section properties",
        "Compute area, inertias, moduli, radii of gyration, and linear mass for facade profiles.",
        "04 · SECTION LIBRARY",
    )
    in_col, out_col = st.columns([0.95, 1.15], gap="large")
    with in_col:
        with st.container(border=True):
            st.markdown("**Profile geometry**")
            sec_project = st.text_input("Project name", "Facade profile check", key="sec_proj")
            s_shape, s_w, s_h, s_t, s_tf, s_tw = section_input_controls("sec", 100.0, 200.0, 5.0)
            density_choice = st.selectbox(
                "Linear mass density reference",
                ["Aluminium (2,700 kg/m³)", "Structural steel (7,850 kg/m³)"],
            )
            rho = 2_700.0 if "Aluminium" in density_choice else 7_850.0

    with out_col:
        try:
            props = build_section(s_shape, s_w, s_h, s_t, s_tf, s_tw)
            mass_kg_m = linear_mass_kg_per_m(props.area_m2, rho)
            with st.container(border=True):
                st.markdown("**Key section metrics**")
                m1, m2, m3 = st.columns(3)
                m1.metric("Area A", f"{props.area_m2 * 1e6:,.1f} mm²")
                m2.metric("Inertia Ix", f"{props.second_moment_area_x_m4 * 1e12:,.1f} mm⁴")
                m3.metric("Inertia Iy", f"{props.second_moment_area_y_m4 * 1e12:,.1f} mm⁴")

                m4, m5, m6 = st.columns(3)
                m4.metric("Sx (top / bot)", f"{props.section_modulus_x_top_m3 * 1e9:,.1f} mm³")
                sy_min = min(
                    props.section_modulus_y_left_m3, props.section_modulus_y_right_m3
                )
                m5.metric("Sy (min)", f"{sy_min * 1e9:,.1f} mm³")
                m6.metric("Linear mass", f"{mass_kg_m:.2f} kg/m")

                render_section_visual(
                    s_shape,
                    s_w,
                    s_h,
                    s_t,
                    flange_mm=s_tf,
                    web_mm=s_tw,
                )

                d1, d2, d3, d4 = st.columns(4)
                d1.metric("Centroid x", f"{props.centroid_x_m * 1e3:.2f} mm")
                d2.metric("Centroid y", f"{props.centroid_y_m * 1e3:.2f} mm")
                d3.metric("Gyration rx", f"{props.radius_gyration_x_m * 1e3:.2f} mm")
                d4.metric("Gyration ry", f"{props.radius_gyration_y_m * 1e3:.2f} mm")

                sec_report = CalculationReport(
                    title=f"Section properties ({s_shape})",
                    project_name=sec_project,
                    calculation_type="Cross-section geometric properties",
                    inputs={
                        "Section type": s_shape,
                        "Outside width × height": f"{s_w:g} × {s_h:g} mm",
                        "Thickness / tf / tw": f"{s_t:g} / {s_tf:g} / {s_tw:g} mm",
                        "Density reference": density_choice,
                    },
                    results={
                        "Area": f"{props.area_m2 * 1e6:,.1f} mm²",
                        "Ix": f"{props.second_moment_area_x_m4 * 1e12:,.1f} mm⁴",
                        "Iy": f"{props.second_moment_area_y_m4 * 1e12:,.1f} mm⁴",
                        "Sx (top / bottom)": (
                            f"{props.section_modulus_x_top_m3 * 1e9:,.1f} / "
                            f"{props.section_modulus_x_bottom_m3 * 1e9:,.1f} mm³"
                        ),
                        "rx / ry": (
                            f"{props.radius_gyration_x_m * 1e3:.2f} / "
                            f"{props.radius_gyration_y_m * 1e3:.2f} mm"
                        ),
                        "Linear mass": f"{mass_kg_m:.2f} kg/m",
                    },
                    assumptions=(
                        "Sharp-cornered rectangular component idealisation (fillets ignored).",
                    ),
                )
                sb1, sb2 = st.columns(2)
                with sb1:
                    st.download_button(
                        "Download PDF report",
                        data=render_pdf_report(sec_report),
                        file_name="facadekit-section-report.pdf",
                        mime="application/pdf",
                        type="primary",
                        use_container_width=True,
                    )
                with sb2:
                    if st.button("Send to Report Studio", use_container_width=True):
                        send_to_report_studio(sec_report)
                        st.toast("Loaded into Report Builder page.", icon="📄")
        except (TypeError, ValueError) as error:
            st.error(f"Input error: {error}")

st.divider()
st.caption(
    "FacadeKit is open source and in alpha. Independently verify engineering inputs, "
    "assumptions, and outputs before any design or construction use."
)
