"""Traceable aluminium extrusion material properties lookup and comparison."""

from __future__ import annotations

import streamlit as st

from facadekit.materials import (
    SOURCE_URL,
    get_aluminium_extrusion_material,
    list_aluminium_extrusion_materials,
)
from facadekit.ui import (
    apply_app_theme,
    render_engineering_notice,
    render_extrusion_process_visual,
    render_page_header,
    render_section_heading,
)

st.set_page_config(page_title="Aluminium Materials | FacadeKit", page_icon="🏢", layout="wide")
apply_app_theme()
render_page_header(
    "Aluminium extrusion materials",
    "Look up and compare traceable minimum mechanical properties for structural aluminium "
    "extrusions, and apply them directly to member calculators.",
    "MATERIAL REFERENCE · AAC DEC 2023",
)
render_engineering_notice(
    "Material-property lookup only. Does not calculate AS/NZS 1664 member capacity, "
    "section classification, local buckling, weld softening, or connection resistance."
)

records = list_aluminium_extrusion_materials()
options = sorted({f"{record.alloy} - {record.temper}" for record in records})

in_col, out_col = st.columns([0.9, 1.2], gap="large")
with in_col:
    render_section_heading(
        "Grade & thickness lookup",
        "Select alloy, temper, and wall thickness to retrieve the exact source band.",
        "01 · MATERIAL SELECTION",
    )
    with st.container(border=True):
        selected = st.selectbox("Alloy and temper", options, index=options.index("6063 - T5"))
        alloy, temper = selected.split(" - ")
        thickness = st.number_input(
            "Wall / specimen thickness (mm)",
            min_value=0.1,
            max_value=200.0,
            value=5.0,
            step=0.5,
        )
        if st.button(
            f"Use {alloy}-{temper} in Mullion & Transom",
            type="primary",
            use_container_width=True,
        ):
            st.session_state["fk_selected_alloy"] = selected
            st.toast(f"Selected {alloy}-{temper} for member calculators.", icon="✅")

        st.divider()
        st.markdown("**Source provenance**")
        st.caption(
            "Australian Aluminium Council, *Aluminium Extrusion Manual* (December 2023) — "
            "Table 13 (pp. 67–68) & Table 28 (p. 83)."
        )
        st.markdown(f"[Open AAC Extrusion Manual (PDF)]({SOURCE_URL})")

with out_col:
    render_section_heading(
        "Selected grade properties",
        "Minimum yield and tensile limits for the matching thickness band.",
        "02 · MECHANICAL LIMITS",
    )
    try:
        material = get_aluminium_extrusion_material(alloy, temper, thickness)
        with st.container(border=True):
            c1, c2, c3 = st.columns(3)
            c1.metric("Min yield strength fy", f"{material.minimum_yield_strength_mpa:.0f} MPa")
            c2.metric("Min tensile strength fu", f"{material.minimum_tensile_strength_mpa:.0f} MPa")
            modulus_txt = (
                f"{material.typical_elastic_modulus_gpa:.0f} GPa"
                if material.typical_elastic_modulus_gpa is not None
                else "Not listed"
            )
            c3.metric("Typical modulus E", modulus_txt)

            band_txt = (
                f"({material.minimum_thickness_exclusive_mm:g}, "
                f"{material.maximum_thickness_inclusive_mm:g}] mm"
                if material.maximum_thickness_inclusive_mm is not None
                else "All thicknesses"
            )
            st.caption(f"Applicable thickness band: **{band_txt}** · Product form: extruded")
            render_extrusion_process_visual(alloy, temper, thickness)
    except ValueError as error:
        st.error(str(error))

render_section_heading(
    "Full extrusion grade comparison",
    "All 12 traceable records from the Australian Aluminium Council manual.",
    "03 · COMPARISON TABLE",
)
table_rows = [
    {
        "Alloy": r.alloy,
        "Temper": r.temper,
        "Thickness band (mm)": (
            f"({r.minimum_thickness_exclusive_mm:g}, {r.maximum_thickness_inclusive_mm:g}]"
            if r.maximum_thickness_inclusive_mm is not None
            else "All"
        ),
        "Min yield fy (MPa)": r.minimum_yield_strength_mpa,
        "Min tensile fu (MPa)": r.minimum_tensile_strength_mpa,
        "Typical E (GPa)": (
            f"{r.typical_elastic_modulus_gpa:.0f}"
            if r.typical_elastic_modulus_gpa is not None
            else "—"
        ),
    }
    for r in records
]
st.dataframe(table_rows, use_container_width=True, hide_index=True)
