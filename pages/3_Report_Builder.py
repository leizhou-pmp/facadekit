"""Generic Streamlit report builder page."""
import json

import streamlit as st

from facadekit.report import CalculationReport, render_pdf_report
from facadekit.ui import apply_app_theme, render_page_header, render_section_heading

st.set_page_config(
    page_title="FacadeKit | Report builder", page_icon="🏢", layout="wide"
)
apply_app_theme()
render_page_header(
    "Calculation report builder",
    "Assemble a clean, traceable PDF record from calculation information that has been checked.",
    "ENGINEERING DOCUMENTATION",
)
render_section_heading(
    "Report details",
    "Provide project information, calculation basis, results and review notes.",
    "01 · REPORT CONTENT",
)

with st.container(border=True):
    st.markdown("**Report content**")
    project = st.text_input("Project name", "Example project")
    title = st.text_input("Report title", "Facade engineering calculation")
    calculation = st.text_input("Calculation type", "User-defined calculation")
    inputs_text = st.text_area(
        "Inputs (JSON object)", '{"Span": "3.6 m", "Net pressure": "-1.0 kPa"}', height=140
    )
    results_text = st.text_area(
        "Results (JSON object)",
        '{"Maximum moment": "2.4 kN·m", "Deflection": "7.2 mm"}',
        height=140,
    )
    assumptions_text = st.text_area("Assumptions (one per line)", "Prismatic elastic member.")
    warnings_text = st.text_area(
        "Warnings and limitations (one per line)",
        "Engineering review required; not a compliance certificate.",
    )

if st.button("Generate PDF report", type="primary"):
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
            assumptions=tuple(line for line in assumptions_text.splitlines() if line.strip()),
            warnings=tuple(line for line in warnings_text.splitlines() if line.strip()),
        )
        pdf = render_pdf_report(report)
        st.success("PDF report generated.")
        st.download_button(
            "Download PDF", data=pdf, file_name="facadekit-calculation-report.pdf",
            mime="application/pdf",
        )
    except (json.JSONDecodeError, TypeError, ValueError, RuntimeError) as error:
        st.error(f"Report error: {error}")
