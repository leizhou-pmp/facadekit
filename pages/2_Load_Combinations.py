"""Live load-combination and governing envelope workbench for FacadeKit."""

from __future__ import annotations

import streamlit as st

from facadekit.load_combinations import (
    LoadCombination,
    combine_load_effects,
    load_effect_envelope,
)
from facadekit.report import CalculationReport, render_pdf_report
from facadekit.ui import (
    apply_app_theme,
    render_engineering_notice,
    render_page_header,
    render_section_heading,
)

st.set_page_config(
    page_title="FacadeKit | Load combinations", page_icon="🏢", layout="wide"
)
apply_app_theme()
render_page_header(
    "Load combinations & envelope",
    "Combine unfactored load effects across multiple user-defined ULS/SLS combinations "
    "and inspect the governing envelope in real time.",
    "DESIGN BASIS · COMBINATIONS",
)
render_engineering_notice(
    "FacadeKit does not prescribe code factors. Starter templates below are editable examples "
    "only—enter factors from your project design basis and verify simultaneity independently."
)

render_section_heading(
    "Characteristic load cases",
    "Enter unfactored effects (Moment, Shear, Deflection) for each active load case.",
    "01 · CHARACTERISTIC EFFECTS",
)

with st.container(border=True):
    proj_col, count_col = st.columns([2, 1])
    with proj_col:
        project_name = st.text_input("Project name", "Facade load combination check")
    with count_col:
        count = int(st.number_input("Load cases", min_value=2, max_value=4, value=3))

    default_names = ["G", "W", "Q", "T"]
    default_moments = [0.6, 2.4, 0.8, 0.2]
    default_shears = [0.9, 3.2, 1.1, 0.3]
    default_defls = [1.5, 9.8, 2.2, 0.5]

    names: list[str] = []
    effects: dict[str, dict[str, float]] = {}
    cols = st.columns(count)
    for i, col in enumerate(cols):
        with col:
            st.markdown(f"**Case {i + 1}**")
            name = st.text_input("Name", default_names[i], key=f"lc_name_{i}")
            moment = st.number_input(
                "Moment (kN·m)", value=default_moments[i], step=0.2, key=f"lc_m_{i}"
            )
            shear = st.number_input(
                "Shear (kN)", value=default_shears[i], step=0.2, key=f"lc_v_{i}"
            )
            defl = st.number_input(
                "Deflection (mm)", value=default_defls[i], step=0.5, key=f"lc_d_{i}"
            )
            names.append(name.strip())
            effects[name.strip()] = {
                "Moment (kN·m)": float(moment),
                "Shear (kN)": float(shear),
                "Deflection (mm)": float(defl),
            }

render_section_heading(
    "Combination matrix",
    "Edit combination names and factors directly in the table; results update live.",
    "02 · FACTOR MATRIX",
)

try:
    if len(set(names)) != len(names) or any(not n for n in names):
        raise ValueError("Load case names must be unique and non-empty.")

    starter_rows = [
        {
            "Combination": "ULS-1 (Gravity + Wind)",
            **{n: (1.2 if i == 0 else 1.0 if i == 1 else 0.0) for i, n in enumerate(names)},
        },
        {
            "Combination": "ULS-2 (Gravity + Imposed)",
            **{n: (1.2 if i == 0 else 1.5 if i == 2 else 0.0) for i, n in enumerate(names)},
        },
        {
            "Combination": "SLS-1 (Serviceability Wind)",
            **{n: (1.0 if i in {0, 1} else 0.0) for i, n in enumerate(names)},
        },
    ]
    edited_matrix = st.data_editor(
        starter_rows,
        num_rows="dynamic",
        use_container_width=True,
        hide_index=True,
        key=f"lc_matrix_{'_'.join(names)}",
    )

    combo_results: dict[str, dict[str, float]] = {}
    summary_rows: list[dict[str, object]] = []
    for idx, row in enumerate(edited_matrix):
        c_name = str(row.get("Combination") or f"Combo {idx + 1}").strip()
        if not c_name:
            continue
        c_factors = {n: float(row.get(n) or 0.0) for n in names}
        combo = LoadCombination(c_name, c_factors)
        combined = combine_load_effects(effects, combo)
        combo_results[c_name] = combined
        summary_rows.append(
            {
                "Combination": c_name,
                "Factors": ", ".join(f"{f:g}{n}" for n, f in c_factors.items() if f != 0),
                "Moment (kN·m)": round(combined["Moment (kN·m)"], 3),
                "Shear (kN)": round(combined["Shear (kN)"], 3),
                "Deflection (mm)": round(combined["Deflection (mm)"], 2),
            }
        )

    if not combo_results:
        st.info("Add at least one combination row to evaluate effects.")
    else:
        envelope = load_effect_envelope(combo_results)
        gov_m = max(combo_results.items(), key=lambda item: abs(item[1]["Moment (kN·m)"]))
        gov_v = max(combo_results.items(), key=lambda item: abs(item[1]["Shear (kN)"]))
        gov_d = max(combo_results.items(), key=lambda item: abs(item[1]["Deflection (mm)"]))

        with st.container(border=True):
            st.markdown("**Governing combined envelope**")
            k1, k2, k3 = st.columns(3)
            k1.metric(
                "Governing moment",
                f"{gov_m[1]['Moment (kN·m)']:.3f} kN·m",
                delta=gov_m[0],
                delta_color="off",
            )
            k2.metric(
                "Governing shear",
                f"{gov_v[1]['Shear (kN)']:.3f} kN",
                delta=gov_v[0],
                delta_color="off",
            )
            k3.metric(
                "Governing deflection",
                f"{gov_d[1]['Deflection (mm)']:.2f} mm",
                delta=gov_d[0],
                delta_color="off",
            )
            st.dataframe(summary_rows, use_container_width=True, hide_index=True)

            report = CalculationReport(
                title="FacadeKit load combination envelope",
                project_name=project_name,
                calculation_type=f"{len(combo_results)} user-defined load combinations",
                inputs={
                    **{f"Case {k}": str(v) for k, v in effects.items()},
                },
                results={
                    "Governing moment": f"{gov_m[1]['Moment (kN·m)']:.3f} kN·m ({gov_m[0]})",
                    "Governing shear": f"{gov_v[1]['Shear (kN)']:.3f} kN ({gov_v[0]})",
                    "Governing deflection": (
                        f"{gov_d[1]['Deflection (mm)']:.2f} mm ({gov_d[0]})"
                    ),
                    **{
                        f"Envelope {eff}": f"[{bounds[0]:.3f}, {bounds[1]:.3f}]"
                        for eff, bounds in envelope.items()
                    },
                },
                assumptions=("Linear algebraic superposition of entered scalar load effects.",),
                warnings=(
                    "Factors are user-defined and not prescribed or certified by FacadeKit.",
                    "Confirm applicable standard, load categories, and sign conventions.",
                ),
            )
            b1, b2 = st.columns(2)
            with b1:
                st.download_button(
                    "Download envelope PDF",
                    data=render_pdf_report(report),
                    file_name="facadekit-load-combinations.pdf",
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
    st.error(f"Input error: {error}")
