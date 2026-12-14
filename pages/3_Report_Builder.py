"""Visual Streamlit report builder for FacadeKit."""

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
    "Turn verified calculation data into a structured, presentation-ready engineering PDF record.",
    "DOCUMENTATION WORKSPACE",
)
render_report_workflow()

stat_columns = st.columns(3)
stat_columns[0].markdown(
    '<div class="fk-report-small-stat"><span>DOCUMENT FORMAT</span>'
    '<strong>A4 · PDF</strong></div>',
    unsafe_allow_html=True,
)
stat_columns[1].markdown(
    '<div class="fk-report-small-stat"><span>CONTENT STRUCTURE</span>'
    '<strong>Inputs · Results · Assumptions</strong></div>',
    unsafe_allow_html=True,
)
stat_columns[2].markdown(
    '<div class="fk-report-small-stat"><span>INTENDED USE</span>'
    '<strong>Engineering review record</strong></div>',
    unsafe_allow_html=True,
)

st.write("")
render_section_heading(
    "Build your calculation report",
    "Add project identity and technical content on the left. The animated preview "
    "on the right shows the report layout.",
    "REPORT CONFIGURATION",
)

left, right = st.columns([1.28, 0.92], gap="large")

with left:
    with st.container(border=True):
        st.markdown("**01 / Project identity**")
        project = st.text_input("Project name", "Example project")
        title = st.text_input("Report title", "Facade engineering calculation")
        calculation = st.text_input("Calculation type", "User-defined calculation")

    with st.container(border=True):
        st.markdown("**02 / Technical content**")
        input_tab, result_tab = st.tabs(["Calculation inputs", "Calculated results"])
        with input_tab:
            inputs_text = st.text_area(
                "Inputs · JSON object",
                '{"Span": "3.6 m", "Net pressure": "-1.0 kPa"}',
                height=170,
                help="Enter a JSON object containing the verified input parameters and units.",
            )
        with result_tab:
            results_text = st.text_area(
                "Results · JSON object",
                '{"Maximum moment": "2.4 kN·m", "Deflection": "7.2 mm"}',
                height=170,
                help="Enter a JSON object containing the results you have reviewed.",
            )

    with st.container(border=True):
        st.markdown("**03 / Engineering notes**")
        notes_tab, limits_tab = st.tabs(["Assumptions", "Warnings & limitations"])
        with notes_tab:
            assumptions_text = st.text_area(
                "One assumption per line",
                "Prismatic elastic member.\nSimply supported at both ends.",
                height=105,
            )
        with limits_tab:
            warnings_text = st.text_area(
                "One warning or limitation per line",
                "Engineering review required; not a compliance certificate.",
                height=105,
            )

    generate = st.button("Generate engineering PDF", type="primary", use_container_width=True)

with right:
    render_report_preview(project, title, calculation)
    with st.container(border=True):
        st.markdown("**Included in the report**")
        st.markdown(
            """
            <div style="display:grid;gap:11px;margin-top:9px;">
              <div style="display:flex;align-items:center;gap:10px;">
                <span style="color:#15917f;font-size:17px;">✦</span>
                <span style="font-size:12px;color:#32485a;">
                  Project and calculation identification
                </span>
              </div>
              <div style="display:flex;align-items:center;gap:10px;">
                <span style="color:#15917f;font-size:17px;">✦</span>
                <span style="font-size:12px;color:#32485a;">User-supplied inputs and results</span>
              </div>
              <div style="display:flex;align-items:center;gap:10px;">
                <span style="color:#15917f;font-size:17px;">✦</span>
                <span style="font-size:12px;color:#32485a;">Assumptions and review warnings</span>
              </div>
              <div style="display:flex;align-items:center;gap:10px;">
                <span style="color:#15917f;font-size:17px;">✦</span>
                <span style="font-size:12px;color:#32485a;">Traceable calculation record</span>
              </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.caption(
            "The PDF is a formatted record of the information you provide. "
            "It does not independently verify calculations or certify code compliance."
        )

if generate:
    try:
        inputs = json.loads(inputs_text)
        results = json.loads(results_text)
        if not isinstance(inputs, dict) or not isinstance(results, dict):
            raise ValueError("Inputs and results must each be JSON objects.")
        report = CalculationReport(
            title=title,
            project_name=project,
            calculation_type=calculation,
            inputs=inputs,
            results=results,
            assumptions=tuple(
                line for line in assumptions_text.splitlines() if line.strip()
            ),
            warnings=tuple(
                line for line in warnings_text.splitlines() if line.strip()
            ),
        )
        pdf = render_pdf_report(report)
        st.success("Your engineering report has been generated.")
        st.download_button(
            "Download engineering PDF",
            data=pdf,
            file_name="facadekit-calculation-report.pdf",
            mime="application/pdf",
            type="primary",
        )
    except (json.JSONDecodeError, TypeError, ValueError, RuntimeError) as error:
        st.error(f"Report error: {error}")
