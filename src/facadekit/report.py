"""Structured calculation reports and optional PDF rendering."""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from io import BytesIO
from typing import Any
from xml.sax.saxutils import escape


@dataclass(frozen=True)
class CalculationReport:
    """Structured inputs and outputs for a traceable calculation report."""

    title: str
    project_name: str
    calculation_type: str
    inputs: dict[str, Any]
    results: dict[str, Any]
    assumptions: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()
    generated_at_utc: str = field(
        default_factory=lambda: datetime.now(timezone.utc).isoformat(timespec="seconds")
    )

    def __post_init__(self) -> None:
        for field_name in ("title", "project_name", "calculation_type"):
            value = getattr(self, field_name)
            if not isinstance(value, str) or not value.strip():
                raise ValueError(f"{field_name} must be a non-empty string")
        if not isinstance(self.inputs, dict) or not isinstance(self.results, dict):
            raise TypeError("inputs and results must be dictionaries")
        if not self.results:
            raise ValueError("results must contain at least one item")
        if not all(isinstance(item, str) for item in (*self.assumptions, *self.warnings)):
            raise TypeError("assumptions and warnings must contain strings")


def report_payload(report: CalculationReport) -> dict[str, Any]:
    """Return a serialisable report payload."""
    if not isinstance(report, CalculationReport):
        raise TypeError("report must be a CalculationReport")
    return {
        "title": report.title,
        "project_name": report.project_name,
        "calculation_type": report.calculation_type,
        "generated_at_utc": report.generated_at_utc,
        "inputs": dict(report.inputs),
        "results": dict(report.results),
        "assumptions": list(report.assumptions),
        "warnings": list(report.warnings),
    }


def render_pdf_report(report: CalculationReport) -> bytes:
    """Render a report to a styled A4 engineering PDF; requires ReportLab."""
    if not isinstance(report, CalculationReport):
        raise TypeError("report must be a CalculationReport")
    try:
        from reportlab.lib import colors
        from reportlab.lib.pagesizes import A4
        from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
        from reportlab.lib.units import mm
        from reportlab.platypus import (
            Paragraph,
            SimpleDocTemplate,
            Spacer,
            Table,
            TableStyle,
        )
    except ImportError as error:
        raise RuntimeError(
            "PDF export requires ReportLab. Install with: pip install 'facadekit[pdf]'"
        ) from error

    navy = colors.HexColor("#0B1E30")
    teal = colors.HexColor("#138A82")
    slate = colors.HexColor("#4B6073")
    ink = colors.HexColor("#152536")
    border = colors.HexColor("#CFDCE6")
    zebra = colors.HexColor("#F4F8FB")
    notice_bg = colors.HexColor("#FFF8EB")
    notice_border = colors.HexColor("#E0B25C")

    buffer = BytesIO()
    page_w = A4[0] - 32 * mm
    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=16 * mm,
        leftMargin=16 * mm,
        topMargin=16 * mm,
        bottomMargin=18 * mm,
        title=report.title,
        author="FacadeKit",
    )

    styles = getSampleStyleSheet()
    banner_kicker = ParagraphStyle(
        "FKKicker",
        parent=styles["Normal"],
        fontName="Helvetica-Bold",
        fontSize=7.5,
        textColor=colors.HexColor("#7CE8D8"),
        spaceAfter=3,
    )
    banner_title = ParagraphStyle(
        "FKTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=15,
        leading=19,
        textColor=colors.white,
        alignment=0,
        spaceAfter=2,
    )
    banner_sub = ParagraphStyle(
        "FKSub",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        leading=12,
        textColor=colors.HexColor("#C2D6E2"),
    )
    section_head = ParagraphStyle(
        "FKHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=10.5,
        leading=14,
        textColor=navy,
        spaceBefore=8,
        spaceAfter=4,
    )
    body = ParagraphStyle(
        "FKBody",
        parent=styles["BodyText"],
        fontName="Helvetica",
        fontSize=8.8,
        leading=12.5,
        textColor=ink,
    )
    meta_label = ParagraphStyle(
        "FKMetaLabel",
        parent=body,
        fontName="Helvetica-Bold",
        fontSize=7.5,
        textColor=slate,
    )
    notice_style = ParagraphStyle(
        "FKNotice",
        parent=body,
        fontSize=8.0,
        leading=11.5,
        textColor=colors.HexColor("#4A3818"),
    )

    header_table = Table(
        [
            [
                Paragraph("FACADEKIT · ENGINEERING CALCULATION RECORD", banner_kicker),
            ],
            [
                Paragraph(escape(report.title), banner_title),
            ],
            [
                Paragraph(
                    f"{escape(report.project_name)} &nbsp;·&nbsp; "
                    f"{escape(report.calculation_type)}",
                    banner_sub,
                ),
            ],
        ],
        colWidths=[page_w],
    )
    header_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), navy),
                ("LINEBELOW", (0, -1), (-1, -1), 3, teal),
                ("LEFTPADDING", (0, 0), (-1, -1), 12),
                ("RIGHTPADDING", (0, 0), (-1, -1), 12),
                ("TOPPADDING", (0, 0), (0, 0), 10),
                ("BOTTOMPADDING", (0, -1), (0, -1), 10),
                ("TOPPADDING", (0, 1), (-1, -1), 1),
                ("BOTTOMPADDING", (0, 0), (-1, -2), 1),
            ]
        )
    )

    meta_table = Table(
        [
            [
                Paragraph("PROJECT", meta_label),
                Paragraph("CALCULATION", meta_label),
                Paragraph("GENERATED (UTC)", meta_label),
            ],
            [
                Paragraph(escape(report.project_name), body),
                Paragraph(escape(report.calculation_type), body),
                Paragraph(escape(report.generated_at_utc), body),
            ],
        ],
        colWidths=[page_w * 0.34, page_w * 0.40, page_w * 0.26],
    )
    meta_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), zebra),
                ("BOX", (0, 0), (-1, -1), 0.5, border),
                ("LINEAFTER", (0, 0), (1, -1), 0.5, border),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
                ("TOPPADDING", (0, 0), (-1, 0), 6),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 1),
                ("TOPPADDING", (0, 1), (-1, 1), 1),
                ("BOTTOMPADDING", (0, 1), (-1, 1), 6),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ]
        )
    )

    story: list[Any] = [header_table, Spacer(1, 6), meta_table, Spacer(1, 8)]

    def add_table(heading: str, entries: dict[str, Any]) -> None:
        story.append(Paragraph(escape(heading.upper()), section_head))
        data = [
            [
                Paragraph("<font color='#FFFFFF'><b>Parameter</b></font>", body),
                Paragraph("<font color='#FFFFFF'><b>Value</b></font>", body),
            ]
        ]
        for key, value in entries.items():
            data.append(
                [
                    Paragraph(f"<b>{escape(str(key))}</b>", body),
                    Paragraph(escape(str(value)), body),
                ]
            )
        table = Table(data, colWidths=[page_w * 0.38, page_w * 0.62], repeatRows=1)
        style_cmds = [
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12364C")),
            ("GRID", (0, 0), (-1, -1), 0.4, border),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]
        for row_idx in range(2, len(data), 2):
            style_cmds.append(("BACKGROUND", (0, row_idx), (-1, row_idx), zebra))
        table.setStyle(TableStyle(style_cmds))
        story.extend([table, Spacer(1, 8)])

    add_table("01 · Inputs", report.inputs)
    add_table("02 · Calculated Results", report.results)

    for heading, entries in (
        ("03 · Engineering Assumptions", report.assumptions),
        ("04 · Warnings and Limitations", report.warnings),
    ):
        if entries:
            story.append(Paragraph(escape(heading.upper()), section_head))
            for item in entries:
                story.append(Paragraph(f"&#8226;&nbsp; {escape(item)}", body))
            story.append(Spacer(1, 6))

    signoff = Table(
        [
            [
                Paragraph("PREPARED BY", meta_label),
                Paragraph("REVIEWED / CHECKED BY", meta_label),
                Paragraph("DATE / REV", meta_label),
            ],
            [Paragraph(" ", body), Paragraph(" ", body), Paragraph(" ", body)],
        ],
        colWidths=[page_w * 0.38, page_w * 0.38, page_w * 0.24],
    )
    signoff.setStyle(
        TableStyle(
            [
                ("BOX", (0, 0), (-1, -1), 0.5, border),
                ("INNERGRID", (0, 0), (-1, -1), 0.4, border),
                ("BACKGROUND", (0, 0), (-1, 0), zebra),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, 0), 5),
                ("BOTTOMPADDING", (0, 0), (-1, 0), 4),
                ("TOPPADDING", (0, 1), (-1, 1), 10),
                ("BOTTOMPADDING", (0, 1), (-1, 1), 10),
            ]
        )
    )
    story.extend([Spacer(1, 4), signoff, Spacer(1, 8)])

    notice_box = Table(
        [
            [
                Paragraph(
                    "<b>Engineering notice:</b> This report is an engineering aid only. "
                    "The responsible engineer must independently verify inputs, load cases, "
                    "assumptions, material properties, design criteria, applicable standards, "
                    "and outputs. This report does not certify code compliance or design "
                    "suitability.",
                    notice_style,
                )
            ]
        ],
        colWidths=[page_w],
    )
    notice_box.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), notice_bg),
                ("BOX", (0, 0), (-1, -1), 0.6, notice_border),
                ("LINEBEFORE", (0, 0), (0, -1), 3, notice_border),
                ("LEFTPADDING", (0, 0), (-1, -1), 9),
                ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    story.append(notice_box)

    def _footer(canvas: Any, doc: Any) -> None:
        canvas.saveState()
        canvas.setFont("Helvetica", 7.5)
        canvas.setFillColor(slate)
        canvas.drawString(16 * mm, 10 * mm, "FacadeKit · Open-source facade engineering toolkit")
        canvas.drawRightString(A4[0] - 16 * mm, 10 * mm, f"Page {doc.page}")
        canvas.restoreState()

    document.build(story, onFirstPage=_footer, onLaterPages=_footer)
    return buffer.getvalue()
