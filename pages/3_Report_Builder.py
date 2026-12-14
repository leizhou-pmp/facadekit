"""Interactive engineering report studio for FacadeKit."""

from __future__ import annotations

import json

import streamlit as st

from facadekit.report import CalculationReport, render_pdf_report
from facadekit.ui import (
    apply_app_theme,
    render_page_header,
    render_report_preview,
    render_report_workflow,
    render_section_heading,
)

st.set_page_config(
    page_title="FacadeKit | Report builder", page_icon="🏢", layout="wide"
)
apply_app_theme()
render_page_header(
    "Engineering report studio",
    "Assemble structured, sign-off-ready A4 PDF calculation records directly from tables "
    "or imported FacadeKit calculations.",
    "DOCUMENTATION WORKSPACE",
)
render_report_workflow()

draft = st.session_state.get("fk_report_draft")
if draft:
    st.info(
        f"Imported active calculation draft: **{draft['title']}** ({draft['project_name']}). "
        "Edit any field below before exporting."
    )

default_project = draft["project_name"] if draft else "Example project"
default_title = draft["title"] if draft else "Facade engineering calculation"
default_calc = draft["calculation_type"] if draft else "User-defined calculation"
default_inputs = (
    [{"Parameter": k, "Value": str(v)} for k, v in draft["inputs"].items()]
    if draft
    else [
        {"Parameter": "Span", "Value": "3.6 m"},
        {"Parameter": "Net wind pressure", "Value": "-1.0 kPa"},
        {"Parameter": "Section", "Value": "RHS 65 × 200 × 4 mm"},
    ]
)
default_results = (
    [{"Parameter": k, "Value": str(v)} for k, v in draft["results"].items()]
    if draft
    else [
        {"Parameter": "Maximum moment", "Value": "2.40 kN·m"},
        {"Parameter": "Maximum deflection", "Value": "7.20 mm (PASS L/250)"},
    ]
)
default_assumptions = (
    "\n".join(draft["assumptions"])
    if draft
    else "Prismatic elastic Euler-Bernoulli member.\nSimply supported at both ends."
)
default_warnings = (
    "\n".join(draft["warnings"])
    if draft
    else "Engineering review required; not a code compliance certificate."
)

render_section_heading(
    "Build your calculation report",
    "Edit project identity and parameter tables on the left; preview and export on the right.",
    "REPORT CONFIGURATION",
)

left, right = st.columns([1.25, 0.9], gap="large")

with left:
    with st.container(border=True):
        st.markdown("**01 / Project identity**")
        project = st.text_input("Project name", default_project)
        title = st.text_input("Report title", default_title)
        calculation = st.text_input("Calculation type", default_calc)

    with st.container(border=True):
        st.markdown("**02 / Technical content**")
        in_tab, res_tab, json_tab = st.tabs(
            ["Inputs table", "Results table", "Import JSON (optional)"]
        )
        with in_tab:
            edited_inputs = st.data_editor(
                default_inputs,
                num_rows="dynamic",
                use_container_width=True,
                hide_index=True,
                key=f"rb_inputs_{default_title}",
            )
        with res_tab:
            edited_results = st.data_editor(
                default_results,
                num_rows="dynamic",
                use_container_width=True,
                hide_index=True,
                key=f"rb_results_{default_title}",
            )
        with json_tab:
            raw_json = st.text_area(
                "Paste JSON with 'inputs' and 'results' objects (optional)",
                value="",
                height=110,
                placeholder='{"inputs": {"Span": "3.6 m"}, "results": {"Deflection": "7.2 mm"}}',
            )

    with st.container(border=True):
        st.markdown("**03 / Assumptions & engineering warnings**")
        notes_tab, limits_tab = st.tabs(["Assumptions", "Warnings & limitations"])
        with notes_tab:
            assumptions_text = st.text_area(
                "One assumption per line", default_assumptions, height=95
            )
        with limits_tab:
            warnings_text = st.text_area(
                "One warning or limitation per line", default_warnings, height=95
            )

inputs_dict = {
    str(r["Parameter"]).strip(): str(r["Value"]).strip()
    for r in edited_inputs
    if r.get("Parameter") and str(r["Parameter"]).strip()
}
results_dict = {
    str(r["Parameter"]).strip(): str(r["Value"]).strip()
    for r in edited_results
    if r.get("Parameter") and str(r["Parameter"]).strip()
}
if raw_json.strip():
    try:
        parsed = json.loads(raw_json)
        if isinstance(parsed.get("inputs"), dict):
            inputs_dict = parsed["inputs"]
        if isinstance(parsed.get("results"), dict):
            results_dict = parsed["results"]
    except json.JSONDecodeError as err:
        st.error(f"JSON parse error: {err}")

with right:
    render_report_preview(project, title, calculation, len(inputs_dict), len(results_dict))
    with st.container(border=True):
        st.markdown("**Included in the exported PDF**")
        st.markdown(
            """
            <div style="display:grid;gap:6px;margin:6px 0 10px;">
              <div class="fk-checklist-item">
                <span class="fk-checklist-star">✦</span>
                <span>Branded header &amp; project metadata block</span>
              </div>
              <div class="fk-checklist-item">
                <span class="fk-checklist-star">✦</span>
                <span>Zebra-striped input and result tables</span>
              </div>
              <div class="fk-checklist-item">
                <span class="fk-checklist-star">✦</span>
                <span>Assumptions, limitations &amp; notice callout</span>
              </div>
              <div class="fk-checklist-item">
                <span class="fk-checklist-star">✦</span>
                <span>Prepared / Checked / Date sign-off grid</span>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        try:
            report = CalculationReport(
                title=title,
                project_name=project,
                calculation_type=calculation,
                inputs=inputs_dict,
                results=results_dict,
                assumptions=tuple(
                    line.strip() for line in assumptions_text.splitlines() if line.strip()
                ),
                warnings=tuple(
                    line.strip() for line in warnings_text.splitlines() if line.strip()
                ),
            )
            st.download_button(
                "Download engineering PDF",
                data=render_pdf_report(report),
                file_name="facadekit-calculation-report.pdf",
                mime="application/pdf",
                type="primary",
                use_container_width=True,
            )
        except (TypeError, ValueError, RuntimeError) as error:
            st.error(f"Report error: {error}")
