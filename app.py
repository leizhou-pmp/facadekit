"""Streamlit interface for FacadeKit's alpha calculation modules.

Run with:
    python -m pip install -e ".[app]"
    streamlit run app.py
"""

import streamlit as st

from facadekit.beam import (
    BeamDistributedLoad,
    BeamPointLoad,
    cantilever_beam,
    check_bending_stress,
    check_deflection,
    continuous_beam,
    simply_supported_beam,
)
from facadekit.section import rectangular_hollow_section, rectangular_solid_section
from facadekit.ui import (
    apply_app_theme,
    render_beam_visual,
    render_continuous_beam_visual,
    render_engineering_notice,
    render_page_header,
    render_section_heading,
    render_section_visual,
    render_wind_facade_visual,
)
from facadekit.wind import (
    mullion_line_load_kN_per_m,
    net_facade_pressure,
    panel_resultant_force_kN,
    velocity_pressure,
)

st.set_page_config(page_title="FacadeKit", page_icon="🏢", layout="wide")
apply_app_theme()
render_page_header(
    "FacadeKit",
    "A calmer, clearer workspace for facade load assessment, member analysis "
    "and engineering records.",
    "FACADE ENGINEERING TOOLKIT",
)

render_engineering_notice(
    "Engineering aid only. Independently verify inputs, load cases, section and "
    "material properties, design criteria and applicable standards. "
    "FacadeKit does not claim code compliance."
)


def build_section(shape: str, width_mm: float, height_mm: float, thickness_mm: float):
    """Build one of the section idealisations currently supported by the app."""
    width_m = width_mm / 1_000.0
    height_m = height_mm / 1_000.0
    if shape == "Rectangular hollow section (RHS)":
        return rectangular_hollow_section(
            width_m=width_m,
            height_m=height_m,
            wall_thickness_m=thickness_mm / 1_000.0,
        )
    return rectangular_solid_section(width_m=width_m, height_m=height_m)


def show_section_properties(properties) -> None:
    """Render the most commonly used geometric properties."""
    first, second, third = st.columns(3)
    first.metric("Area", f"{properties.area_m2 * 1e6:,.1f} mm²")
    second.metric("Ix", f"{properties.second_moment_area_x_m4 * 1e12:,.1f} mm⁴")
    third.metric("Iy", f"{properties.second_moment_area_y_m4 * 1e12:,.1f} mm⁴")

    first, second, third = st.columns(3)
    first.metric("Sx top", f"{properties.section_modulus_x_top_m3 * 1e9:,.1f} mm³")
    second.metric("Sx bottom", f"{properties.section_modulus_x_bottom_m3 * 1e9:,.1f} mm³")
    third.metric("Centroid y", f"{properties.centroid_y_m * 1e3:,.2f} mm")


module_options = [
    ("01", "Wind pressure", "module_wind_pressure"),
    ("02", "Mullion beam", "module_mullion_beam"),
    ("03", "Continuous beam", "module_continuous_beam"),
    ("04", "Section properties", "module_section_properties"),
]
if "active_calculation_module" not in st.session_state:
    st.session_state["active_calculation_module"] = "Wind pressure"

top_navigation = st.columns(2, gap="medium")
bottom_navigation = st.columns(2, gap="medium")
for index, (number, label, key) in enumerate(module_options):
    target_column = top_navigation[index] if index < 2 else bottom_navigation[index - 2]
    with target_column:
        is_active = st.session_state["active_calculation_module"] == label
        if st.button(
            f"{number}   {label}",
            key=key,
            type="primary" if is_active else "secondary",
            use_container_width=True,
        ):
            st.session_state["active_calculation_module"] = label
            st.rerun()

active_module = st.session_state["active_calculation_module"]

if active_module == "Wind pressure":
    render_section_heading(
        "Wind pressure and facade load effects",
        "Translate user-defined wind parameters into panel forces and mullion line loads.",
        "01 · WIND ACTIONS",
    )
    with st.container(border=True):
        st.markdown("**Input parameters**")
        left, right = st.columns(2)
        with left:
            speed = st.number_input("Wind speed (m/s)", min_value=0.0, value=40.0, step=1.0)
            density = st.number_input(
                "Air density (kg/m³)", min_value=0.001, value=1.225, step=0.025, format="%.3f"
            )
            q_external = velocity_pressure(speed, density)
            st.metric("External velocity pressure", f"{q_external:,.1f} Pa")
            cpe = st.number_input("External pressure coefficient, Cpe", value=-0.8, step=0.1)
        with right:
            q_internal_default = q_external / 1_000.0
            q_internal_kpa = st.number_input(
                "Internal reference pressure (kPa)",
                min_value=0.0,
                value=float(q_internal_default),
                step=0.1,
            )
            cpi = st.number_input("Internal pressure coefficient, Cpi", value=0.2, step=0.1)
            panel_area = st.number_input("Panel area (m²)", min_value=0.001, value=3.6, step=0.1)
            tributary_width = st.number_input(
                "Mullion tributary width (m)", min_value=0.001, value=1.5, step=0.1
            )


    pressure = net_facade_pressure(
        external_velocity_pressure_pa=q_external,
        external_pressure_coefficient=cpe,
        internal_velocity_pressure_pa=q_internal_kpa * 1_000.0,
        internal_pressure_coefficient=cpi,
    )
    force = panel_resultant_force_kN(pressure, panel_area)
    line_load = mullion_line_load_kN_per_m(pressure, tributary_width)
    with st.container(border=True):
        st.markdown("**Calculated response**")
        st.divider()
        one, two, three = st.columns(3)
        one.metric("Net facade pressure", f"{pressure:,.1f} Pa")
        two.metric("Panel resultant", f"{force:,.3f} kN")
        three.metric("Mullion line load", f"{line_load:,.3f} kN/m")
        st.caption(
            "Positive net pressure is inward; negative pressure is outward suction. "
            "Coefficients and reference pressures are user inputs, not code-derived values."
        )

    render_wind_facade_visual(pressure)


elif active_module == "Mullion beam":
    render_section_heading(
        "Elastic mullion beam idealisation",
        "Review the response of a simply supported or cantilever mullion under the entered loads.",
        "02 · MEMBER ANALYSIS",
    )
    st.info(
        "Loads are entered as downward magnitudes. Analyse inward and outward "
        "wind load cases separately. The model assumes a prismatic, linearly "
        "elastic Euler-Bernoulli beam."
    )
    with st.container(border=True):
        st.markdown("**Member and loading parameters**")
        left, right = st.columns(2)
        with left:
            model = st.selectbox("Support model", ["Simply supported", "Cantilever"])
            span = st.number_input("Span (m)", min_value=0.001, value=3.6, step=0.1)
            elastic_modulus_gpa = st.number_input(
                "Elastic modulus (GPa)", min_value=0.001, value=70.0, step=1.0
            )
            shape = st.selectbox(
                "Section idealisation",
                ["Rectangular hollow section (RHS)", "Solid rectangle"],
            )
        with right:
            width_mm = st.number_input("Outside width (mm)", min_value=0.1, value=100.0, step=5.0)
            height_mm = st.number_input("Outside height (mm)", min_value=0.1, value=200.0, step=5.0)
            thickness_mm = 5.0
            if shape == "Rectangular hollow section (RHS)":
                thickness_mm = st.number_input(
                    "Wall thickness (mm)", min_value=0.1, value=5.0, step=0.5
                )
            udl_kn_m = st.number_input(
                "Full-span UDL (kN/m)", min_value=0.0, value=1.47, step=0.1
            )
            point_load_kn = st.number_input(
                "Point load (kN)", min_value=0.0, value=0.0, step=0.5
            )
            point_load_position = st.number_input(
                "Point load position from left support / fixed end (m)",
                min_value=0.0,
                max_value=float(span),
                value=float(span / 2.0 if model == "Simply supported" else span),
                step=0.1,
            )
            limit_ratio = st.selectbox("Deflection limit", [200, 250, 300, 360, 500], index=1)


    try:
        section = build_section(shape, width_mm, height_mm, thickness_mm)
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
        stress = check_bending_stress(beam, section_modulus)
        deflection = check_deflection(beam, float(limit_ratio))

        st.divider()
        a, b, c, d = st.columns(4)
        a.metric("Maximum shear", f"{beam.max_shear_force_n / 1_000:.3f} kN")
        b.metric("Maximum moment", f"{beam.max_bending_moment_nm / 1_000:.3f} kN·m")
        c.metric("Maximum moment location", f"{beam.max_bending_moment_location_m:.2f} m")
        d.metric("Maximum deflection", f"{beam.max_deflection_m * 1_000:.2f} mm")
        st.metric("Elastic bending stress", f"{stress.bending_stress_mpa:.2f} MPa")
        if deflection.passes:
            st.success(
                f"Deflection is within the selected L/{limit_ratio} limit "
                f"({deflection.allowable_deflection_m * 1_000:.2f} mm)."
            )
        else:
            st.error(
                f"Deflection exceeds the selected L/{limit_ratio} limit "
                f"({deflection.allowable_deflection_m * 1_000:.2f} mm)."
            )
        st.caption(
            "Bending stress is an elastic demand only. No alloy/temper strength, "
            "resistance factor, local buckling, shear capacity, or connection check is applied."
        )
        render_beam_visual(
            span,
            model,
            beam.max_deflection_m * 1_000.0,
            udl_kn_m,
            point_load_kn,
        )
    except (TypeError, ValueError) as error:
        st.error(f"Input error: {error}")

elif active_module == "Continuous beam":
    render_section_heading(
        "Multi-span continuous mullion idealisation",
        "Analyse support reactions and elastic member response across two to five connected spans.",
        "03 · CONTINUOUS SYSTEMS",
    )
    st.info(
        "All supports restrain vertical displacement and allow continuous rotation. "
        "The solver assumes constant EI, rigid joints, and downward load magnitudes."
    )
    with st.container(border=True):
        st.markdown("**Member properties and span loading**")
        span_count = st.number_input(
            "Number of spans", min_value=2, max_value=5, value=2, step=1
        )
        left, right = st.columns(2)
        with left:
            continuous_modulus_gpa = st.number_input(
                "Elastic modulus (GPa)", min_value=0.001, value=70.0, step=1.0,
                key="continuous_modulus",
            )
            continuous_shape = st.selectbox(
                "Section idealisation",
                ["Rectangular hollow section (RHS)", "Solid rectangle"],
                key="continuous_shape",
            )
            continuous_width_mm = st.number_input(
                "Outside width (mm)", min_value=0.1, value=100.0, step=5.0,
                key="continuous_width",
            )
        with right:
            continuous_height_mm = st.number_input(
                "Outside height (mm)", min_value=0.1, value=200.0, step=5.0,
                key="continuous_height",
            )
            continuous_thickness_mm = 5.0
            if continuous_shape == "Rectangular hollow section (RHS)":
                continuous_thickness_mm = st.number_input(
                    "Wall thickness (mm)", min_value=0.1, value=5.0, step=0.5,
                    key="continuous_thickness",
                )
            continuous_deflection_limit = st.selectbox(
                "Deflection limit", [200, 250, 300, 360, 500], index=1,
                key="continuous_deflection_limit",
            )
    
        span_lengths = []
        span_udls = []
        point_loads = []
        partial_loads = []
        st.markdown("**Span loading**")
        span_columns = st.columns(int(span_count))
        for index, column in enumerate(span_columns):
            with column:
                st.markdown(f"**Span {index + 1}**")
                span_length = st.number_input(
                    "Length (m)", min_value=0.1, value=4.0, step=0.1,
                    key=f"continuous_span_length_{index}",
                )
                udl = st.number_input(
                    "Full-span UDL (kN/m)", min_value=0.0, value=1.0, step=0.1,
                    key=f"continuous_udl_{index}",
                )
                span_partial_loads = []
                partial_enabled = st.checkbox(
                    "Add partial-span UDL",
                    value=False,
                    key=f"continuous_partial_enabled_{index}",
                )
                if partial_enabled:
                    partial_start = st.number_input(
                        "Partial UDL start (m)",
                        min_value=0.0,
                        value=float(span_length * 0.25),
                        step=0.1,
                        key=f"continuous_partial_start_{index}",
                    )
                    partial_end = st.number_input(
                        "Partial UDL end (m)",
                        min_value=0.0,
                        value=float(span_length * 0.75),
                        step=0.1,
                        key=f"continuous_partial_end_{index}",
                    )
                    partial_intensity = st.number_input(
                        "Partial UDL (kN/m)",
                        min_value=0.0,
                        value=1.0,
                        step=0.1,
                        key=f"continuous_partial_intensity_{index}",
                    )
                    if partial_intensity > 0.0 and partial_end > partial_start:
                        span_partial_loads.append(
                            BeamDistributedLoad(
                                start_m=float(partial_start),
                                end_m=float(partial_end),
                                magnitude_n_per_m=float(partial_intensity) * 1_000.0,
                            )
                        )
                    elif partial_intensity > 0.0:
                        st.warning("Partial UDL end position must be greater than its start.")
                point_load = st.number_input(
                    "Point load (kN)", min_value=0.0, value=0.0, step=0.5,
                    key=f"continuous_point_load_{index}",
                )
                point_position = st.number_input(
                    "Point position from left (m)",
                    min_value=0.0,
                    max_value=float(span_length),
                    value=float(span_length / 2.0),
                    step=0.1,
                    key=f"continuous_point_position_{index}",
                )
                span_lengths.append(float(span_length))
                span_udls.append(float(udl) * 1_000.0)
                partial_loads.append(span_partial_loads)
                span_loads = []
                if point_load > 0.0:
                    span_loads.append(
                        BeamPointLoad(
                            position_m=float(point_position),
                            magnitude_n=float(point_load) * 1_000.0,
                        )
                    )
                point_loads.append(span_loads)


    try:
        continuous_section = build_section(
            continuous_shape,
            continuous_width_mm,
            continuous_height_mm,
            continuous_thickness_mm,
        )
        result = continuous_beam(
            span_lengths_m=span_lengths,
            elastic_modulus_pa=continuous_modulus_gpa * 1e9,
            second_moment_area_m4=continuous_section.second_moment_area_x_m4,
            udl_n_per_m=span_udls,
            point_loads_by_span=point_loads,
            distributed_loads_by_span=partial_loads,
        )
        st.divider()
        st.markdown("**Support reactions (positive upward)**")
        reaction_columns = st.columns(len(result.support_reactions_n))
        for index, (column, reaction) in enumerate(
            zip(reaction_columns, result.support_reactions_n, strict=True)
        ):
            column.metric(f"Support {index + 1}", f"{reaction / 1_000:.3f} kN")

        st.markdown("**Span results**")
        result_columns = st.columns(len(result.spans))
        section_modulus = min(
            continuous_section.section_modulus_x_top_m3,
            continuous_section.section_modulus_x_bottom_m3,
        )
        for index, (column, span_result) in enumerate(
            zip(result_columns, result.spans, strict=True)
        ):
            stress = check_bending_stress(span_result, section_modulus)
            deflection = check_deflection(
                span_result, float(continuous_deflection_limit)
            )
            with column:
                st.markdown(f"**Span {index + 1}**")
                st.metric("Peak shear", f"{span_result.max_shear_force_n / 1_000:.3f} kN")
                st.metric(
                    "Peak moment (signed)",
                    f"{span_result.max_bending_moment_nm / 1_000:.3f} kN·m",
                )
                st.metric(
                    "Moment location",
                    f"{span_result.max_bending_moment_location_m:.2f} m",
                )
                st.metric(
                    "Maximum deflection",
                    f"{span_result.max_deflection_m * 1_000:.2f} mm",
                )
                st.caption(f"Elastic bending stress: {stress.bending_stress_mpa:.2f} MPa")
                st.caption(
                    f"L/{continuous_deflection_limit} deflection: "
                    f"{'PASS' if deflection.passes else 'FAIL'}"
                )
        st.caption(
            f"Total applied downward load: {result.total_applied_load_n / 1_000:.3f} kN. "
            "Hogging moment is negative; sagging moment is positive. "
            "All output remains an elastic analysis, not a code capacity check."
        )
        render_continuous_beam_visual(
            len(result.spans),
            max(span_result.max_deflection_m for span_result in result.spans) * 1_000.0,
        )
    except (TypeError, ValueError) as error:
        st.error(f"Input error: {error}")

elif active_module == "Section properties":
    render_section_heading(
        "Geometric section properties",
        "Calculate basic geometric properties for idealised rectangular and RHS sections.",
        "04 · SECTION LIBRARY",
    )
    with st.container(border=True):
        st.markdown("**Section dimensions**")
        left, right = st.columns(2)
        with left:
            section_shape = st.selectbox(
                "Section type",
                ["Rectangular hollow section (RHS)", "Solid rectangle"],
                key="section_type",
            )
            section_width = st.number_input(
                "Width (mm)", min_value=0.1, value=100.0, step=5.0, key="section_width"
            )
        with right:
            section_height = st.number_input(
                "Height (mm)", min_value=0.1, value=200.0, step=5.0, key="section_height"
            )
            section_thickness = 5.0
            if section_shape == "Rectangular hollow section (RHS)":
                section_thickness = st.number_input(
                    "Wall thickness (mm)",
                    min_value=0.1,
                    value=5.0,
                    step=0.5,
                    key="section_thickness",
                )


    try:
        properties = build_section(
            section_shape, section_width, section_height, section_thickness
        )
        show_section_properties(properties)
        render_section_visual(
            section_shape,
            section_width,
            section_height,
            section_thickness,
        )
        with st.container(border=True):
            st.markdown("**Additional geometric properties**")
            detail_top = st.columns(3)
            detail_top[0].metric(
                "Centroid x",
                f"{properties.centroid_x_m * 1_000.0:,.2f} mm",
            )
            detail_top[1].metric(
                "Centroid y",
                f"{properties.centroid_y_m * 1_000.0:,.2f} mm",
            )
            detail_top[2].metric(
                "Product moment Ixy",
                f"{properties.product_moment_area_xy_m4 * 1e12:,.1f} mm⁴",
            )
            detail_bottom = st.columns(2)
            detail_bottom[0].metric(
                "Radius of gyration rx",
                f"{properties.radius_gyration_x_m * 1_000.0:,.2f} mm",
            )
            detail_bottom[1].metric(
                "Radius of gyration ry",
                f"{properties.radius_gyration_y_m * 1_000.0:,.2f} mm",
            )
    except (TypeError, ValueError) as error:
        st.error(f"Input error: {error}")

st.divider()
st.caption(
    "FacadeKit is open source and currently in alpha. Verify engineering inputs "
    "and outputs independently before any design or construction use."
)
