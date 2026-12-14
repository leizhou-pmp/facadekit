"""Streamlit interface for FacadeKit's alpha calculation modules.

Run with:
    python -m pip install -e ".[app]"
    streamlit run app.py
"""

import streamlit as st

from facadekit.beam import (
    cantilever_beam,
    check_bending_stress,
    check_deflection,
    simply_supported_beam,
)
from facadekit.section import rectangular_hollow_section, rectangular_solid_section
from facadekit.wind import (
    mullion_line_load_kN_per_m,
    net_facade_pressure,
    panel_resultant_force_kN,
    velocity_pressure,
)

st.set_page_config(page_title="FacadeKit", page_icon="🏢", layout="wide")
st.title("FacadeKit")
st.caption("Open-source facade engineering calculations | Alpha")

st.warning(
    "Engineering aid only. Check all inputs, load cases, section properties, "
    "material data, design criteria, and applicable standards independently. "
    "The current tools do not claim code compliance."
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


wind_tab, beam_tab, section_tab = st.tabs(
    ["Wind pressure", "Mullion beam", "Section properties"]
)

with wind_tab:
    st.subheader("Wind pressure and facade load effects")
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
    st.divider()
    one, two, three = st.columns(3)
    one.metric("Net facade pressure", f"{pressure:,.1f} Pa")
    two.metric("Panel resultant", f"{force:,.3f} kN")
    three.metric("Mullion line load", f"{line_load:,.3f} kN/m")
    st.caption(
        "Positive net pressure is inward; negative pressure is outward suction. "
        "Coefficients and reference pressures are user inputs, not code-derived values."
    )

with beam_tab:
    st.subheader("Elastic mullion beam idealisation")
    st.info(
        "Loads are entered as downward magnitudes. Analyse inward and outward "
        "wind load cases separately. The model assumes a prismatic, linearly "
        "elastic Euler-Bernoulli beam."
    )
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
    except (TypeError, ValueError) as error:
        st.error(f"Input error: {error}")

with section_tab:
    st.subheader("Geometric section properties")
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
                "Wall thickness (mm)", min_value=0.1, value=5.0, step=0.5, key="section_thickness"
            )

    try:
        properties = build_section(
            section_shape, section_width, section_height, section_thickness
        )
        show_section_properties(properties)
        st.write(
            {
                "Centroid x (mm)": properties.centroid_x_m * 1_000.0,
                "Centroid y (mm)": properties.centroid_y_m * 1_000.0,
                "Ixy (mm⁴)": properties.product_moment_area_xy_m4 * 1e12,
                "rx (mm)": properties.radius_gyration_x_m * 1_000.0,
                "ry (mm)": properties.radius_gyration_y_m * 1_000.0,
            }
        )
    except (TypeError, ValueError) as error:
        st.error(f"Input error: {error}")

st.divider()
st.caption(
    "FacadeKit is open source and currently in alpha. Verify engineering inputs "
    "and outputs independently before any design or construction use."
)
