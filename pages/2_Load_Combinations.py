"""Streamlit page for user-defined load combinations and report export."""
import streamlit as st

from facadekit.load_combinations import (
    LoadCombination,
    combine_load_effects,
    load_effect_envelope,
)
from facadekit.report import CalculationReport, render_pdf_report
from facadekit.ui import apply_app_theme, render_page_header, render_section_heading

st.set_page_config(
    page_title="FacadeKit | Load combinations", page_icon="🏢", layout="wide"
)
apply_app_theme()
render_page_header(
    "Load combinations",
    "Build project-defined combinations from verified load effects and factors.",
    "DESIGN BASIS",
)
render_section_heading(
    "Load case inputs",
    "Enter each case and its corresponding project-specific factor and effects.",
    "01 · INPUTS",
)
st.warning(
    "FacadeKit does not prescribe ULS/SLS factors. Enter factors from the project "
    "design basis and verify load categories and simultaneity independently."
)

with st.container(border=True):
    st.markdown("**Load case inputs**")
    count = st.number_input("Number of load cases", min_value=2, max_value=4, value=2)
    names = []
    factors = {}
    effects = {}
    cols = st.columns(int(count))
    for i, col in enumerate(cols):
        with col:
            st.markdown(f"**Load case {i + 1}**")
            name = st.text_input(
                "Case name", ["G", "W", "Q", "Other"][i], key=f"case_name_{i}"
            )
            factor = st.number_input(
                "Combination factor", value=1.0, step=0.1, key=f"factor_{i}"
            )
            moment = st.number_input("Moment (kN·m)", value=0.0, step=0.5, key=f"moment_{i}")
            shear = st.number_input("Shear (kN)", value=0.0, step=0.5, key=f"shear_{i}")
            deflection = st.number_input(
                "Deflection (mm)", value=0.0, step=0.5, key=f"deflection_{i}"
            )
            names.append(name)
            factors[name] = float(factor)
            effects[name] = {
                "Moment_kNm": float(moment),
                "Shear_kN": float(shear),
                "Deflection_mm": float(deflection),
            }


if st.button("Calculate combination", type="primary"):
    try:
        if len(set(names)) != len(names) or any(not name.strip() for name in names):
            raise ValueError("Load case names must be unique and non-empty.")
        combo = LoadCombination("User-defined combination", factors)
        combined = combine_load_effects(effects, combo)
        envelope = load_effect_envelope(effects)
        st.subheader("Combined effects")
        st.table([{"Effect": key, "Combined value": value} for key, value in combined.items()])
        st.subheader("Characteristic case envelope")
        st.table([
            {"Effect": key, "Minimum": bounds[0], "Maximum": bounds[1]}
            for key, bounds in envelope.items()
        ])
        report = CalculationReport(
            title="FacadeKit load combination",
            project_name="User-entered project",
            calculation_type=combo.name,
            inputs={
                **{f"{name} factor": value for name, value in combo.factors.items()},
                **{f"{name} effects": str(value) for name, value in effects.items()},
            },
            results={key: value for key, value in combined.items()},
            assumptions=("Linear algebraic combination of supplied scalar effects.",),
            warnings=(
                "Factors are user-defined and are not prescribed or verified by FacadeKit.",
                "Confirm the applicable standard, load combinations and sign convention.",
            ),
        )
        st.download_button(
            "Download calculation report (PDF)",
            data=render_pdf_report(report),
            file_name="facadekit-load-combination-report.pdf",
            mime="application/pdf",
        )
    except (TypeError, ValueError, RuntimeError) as error:
        st.error(f"Input error: {error}")
