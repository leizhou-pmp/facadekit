"""Streamlit lookup for traceable aluminium extrusion material properties."""

import streamlit as st

from facadekit.materials import (
    SOURCE_URL,
    get_aluminium_extrusion_material,
    list_aluminium_extrusion_materials,
)
from facadekit.ui import (
    apply_app_theme,
    render_extrusion_process_visual,
    render_page_header,
    render_section_heading,
)

st.set_page_config(page_title="Aluminium Materials | FacadeKit", page_icon="🏢", layout="wide")
apply_app_theme()
render_page_header(
    "Aluminium extrusion materials",
    "Look up selected minimum mechanical properties with a visible source trail.",
    "MATERIAL REFERENCE",
)
render_section_heading(
    "Material property lookup",
    "Select the alloy, temper and specimen thickness to retrieve the corresponding source band.",
    "01 · MATERIAL SELECTION",
)

st.warning(
    "Material-property lookup only. This page does not calculate AS/NZS 1664 "
    "member capacity, structural section classification, local buckling, weld "
    "softening, or connection resistance."
)

with st.container(border=True):
    st.markdown("**Material selection**")
    records = list_aluminium_extrusion_materials()
    options = sorted({f"{record.alloy} - {record.temper}" for record in records})
    selected = st.selectbox("Alloy and temper", options, index=options.index("6063 - T5"))
    alloy, temper = selected.split(" - ")
    thickness = st.number_input(
        "Extrusion wall / specimen thickness (mm)",
        min_value=0.1,
        max_value=200.0,
        value=5.0,
        step=0.5,
    )


try:
    material = get_aluminium_extrusion_material(alloy, temper, thickness)
    with st.container(border=True):
        st.markdown("**Selected material properties**")
        yield_col, tensile_col, modulus_col = st.columns(3)
        yield_col.metric(
            "Minimum yield strength",
            f"{material.minimum_yield_strength_mpa:.0f} MPa",
        )
        tensile_col.metric(
            "Minimum tensile strength",
            f"{material.minimum_tensile_strength_mpa:.0f} MPa",
        )
        if material.typical_elastic_modulus_gpa is None:
            modulus_col.metric("Typical elastic modulus", "Not listed")
        else:
            modulus_col.metric(
                "Typical elastic modulus",
                f"{material.typical_elastic_modulus_gpa:.0f} GPa",
            )

    render_extrusion_process_visual(alloy, temper, thickness)
    if material.maximum_thickness_inclusive_mm is not None:
        st.caption(
            f"Applicable source thickness band: "
            f"({material.minimum_thickness_exclusive_mm:g}, "
            f"{material.maximum_thickness_inclusive_mm:g}] mm"
        )
    else:
        st.caption("The source lists this grade for all thicknesses.")
except ValueError as error:
    st.error(str(error))

st.divider()
st.markdown("**Source provenance**")
st.write("Australian Aluminium Council, Aluminium Extrusion Manual, December 2023")
st.write("Table 13, Mechanical Property Limits – Extruded Products, pages 67–68")
st.write("Elastic modulus: Table 28, typical average properties (where listed).")
st.markdown(f"[Open Australian Aluminium Council manual]({SOURCE_URL})")
st.caption(
    "Use supplier certification and the project-adopted standard. Values near "
    "welds, after heat treatment, or for other product forms require separate review."
)
