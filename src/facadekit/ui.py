"""Shared visual system and engineering SVG components for FacadeKit."""

from __future__ import annotations

from html import escape
from typing import TYPE_CHECKING

import streamlit as st

if TYPE_CHECKING:
    from facadekit.beam_profile import BeamProfile

UI_VERSION = 2


def apply_app_theme() -> None:
    """Apply a unified, high-contrast dark architectural workbench theme."""
    st.markdown(
        """
        <style>
        :root {
            --fk-bg: #07111c;
            --fk-surface: #0d1e2e;
            --fk-surface-2: #12283c;
            --fk-border: #1e3a4f;
            --fk-border-strong: #2d556e;
            --fk-ink: #eaf3f8;
            --fk-muted: #8ea6b8;
            --fk-brand: #2ad4c1;
            --fk-brand-deep: #138a82;
            --fk-pass: #34d399;
            --fk-warn: #f59e0b;
            --fk-fail: #f87171;
        }
        html, body, [class*="css"] {
            font-family: Inter, ui-sans-serif, system-ui, -apple-system,
                         BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        [data-testid="stAppViewContainer"] {
            background:
                radial-gradient(ellipse at 82% -5%, rgba(42,212,193,.11), transparent 36%),
                radial-gradient(ellipse at 8% 100%, rgba(30,104,154,.10), transparent 40%),
                linear-gradient(155deg, #060f19 0%, #091624 52%, #0a1b2a 100%);
            color: var(--fk-ink);
        }
        [data-testid="stHeader"] {
            background: rgba(7,17,28,.85);
            backdrop-filter: blur(12px);
        }
        [data-testid="stMainBlockContainer"], .stMainBlockContainer, .block-container {
            box-sizing: border-box !important;
            width: 100% !important;
            max-width: 1560px !important;
            margin: 0 auto !important;
            padding: 1.5rem clamp(18px, 2.8vw, 44px) 2.75rem !important;
        }
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #06101b 0%, #0a1927 100%);
            border-right: 1px solid var(--fk-border);
        }
        section[data-testid="stSidebar"] > div { padding-top: 0.85rem; }
        [data-testid="stSidebarNav"] { padding-top: 0.25rem; }
        [data-testid="stSidebarNav"] a {
            border-radius: 10px;
            margin: 2px 8px;
            min-height: 2.35rem;
            color: #a6bece;
            transition: background .15s ease, color .15s ease;
        }
        [data-testid="stSidebarNav"] a:hover {
            background: rgba(42,212,193,.11);
            color: #e9fffb;
        }
        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background: linear-gradient(90deg, rgba(42,212,193,.22), rgba(42,212,193,.06));
            color: #8bf2e3;
            font-weight: 650;
            border-left: 2.5px solid var(--fk-brand);
        }
        .fk-sidebar-brand {
            display: flex;
            align-items: center;
            gap: 11px;
            padding: 4px 10px 15px;
            margin: 0 8px 10px;
            border-bottom: 1px solid var(--fk-border);
        }
        .fk-monogram {
            display: flex;
            align-items: center;
            justify-content: center;
            width: 36px;
            height: 36px;
            border-radius: 10px;
            color: #062124;
            background: linear-gradient(145deg, #4bf0dc, #179b93);
            font-size: 13px;
            font-weight: 850;
            letter-spacing: -.04em;
            box-shadow: 0 4px 14px rgba(42,212,193,.28);
        }
        .fk-brand-name { color: #f2f9fc; font-size: 15px; font-weight: 760; }
        .fk-brand-caption { color: var(--fk-muted); font-size: 10.5px; margin-top: 1px; }

        /* Compact Precision Page Header */
        .fk-page-header {
            position: relative;
            overflow: hidden;
            padding: 20px 26px;
            margin-bottom: 16px;
            border: 1px solid rgba(77,196,184,.24);
            border-radius: 16px;
            background:
                radial-gradient(ellipse at 86% 10%, rgba(42,212,193,.19), transparent 38%),
                linear-gradient(112deg, #0a1929 0%, #0f293d 55%, #0d454a 100%);
            box-shadow: 0 12px 30px rgba(0,0,0,.22);
        }
        .fk-page-header:before {
            content: "";
            position: absolute;
            inset: 0;
            opacity: .20;
            pointer-events: none;
            background-image:
                linear-gradient(rgba(160,224,220,.12) 1px, transparent 1px),
                linear-gradient(90deg, rgba(160,224,220,.12) 1px, transparent 1px);
            background-size: 28px 28px;
            mask-image: linear-gradient(90deg, black, transparent 82%);
        }
        .fk-eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 7px;
            color: #7ee8d9;
            font-size: 10px;
            font-weight: 750;
            letter-spacing: .12em;
            text-transform: uppercase;
            margin-bottom: 6px;
            position: relative;
            z-index: 2;
        }
        .fk-eyebrow-dot {
            width: 6px;
            height: 6px;
            border-radius: 99px;
            background: #4ef0d7;
            box-shadow: 0 0 0 3px rgba(78,240,215,.16), 0 0 12px rgba(78,240,215,.7);
        }
        .fk-heading-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 20px;
            position: relative;
            z-index: 2;
        }
        .fk-heading-copy { max-width: 720px; }
        .fk-page-title {
            color: #f6fbff;
            font-size: clamp(23px, 2.5vw, 31px);
            line-height: 1.14;
            letter-spacing: -.035em;
            font-weight: 760;
            margin: 0;
        }
        .fk-page-subtitle {
            color: #bad0dd;
            font-size: 13px;
            line-height: 1.55;
            margin: 6px 0 0;
        }
        .fk-hero-art {
            flex: 0 0 auto;
            width: 220px;
            height: 100px;
            opacity: .92;
            pointer-events: none;
        }
        .fk-hero-mullion { stroke: #9ce6dc; stroke-width: 1.5; opacity: .85; }
        .fk-hero-flow {
            fill: none;
            stroke: #56efd5;
            stroke-width: 2;
            stroke-linecap: round;
            stroke-dasharray: 5 8;
            animation: fk-flow 2.4s linear infinite;
        }

        /* Section headings & Notice */
        .fk-section-heading { margin: 2px 0 12px; }
        .fk-section-kicker {
            color: #4bd8c6;
            font-size: 10px;
            font-weight: 760;
            letter-spacing: .12em;
            text-transform: uppercase;
            margin-bottom: 3px;
        }
        .fk-section-title {
            color: #edf6fb;
            font-size: 18px;
            font-weight: 730;
            letter-spacing: -.02em;
            margin: 0;
        }
        .fk-section-caption {
            color: var(--fk-muted);
            font-size: 12px;
            margin: 3px 0 0;
            line-height: 1.5;
        }
        .fk-engineering-notice {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 9px 14px;
            margin: 0 0 14px;
            border: 1px solid rgba(235,190,98,.26);
            border-radius: 10px;
            background: rgba(88,65,28,.24);
            color: #d6dde2;
            font-size: 11.5px;
            line-height: 1.48;
        }
        .fk-notice-mark {
            display: flex;
            align-items: center;
            justify-content: center;
            width: 18px;
            height: 18px;
            flex: 0 0 18px;
            border-radius: 50%;
            border: 1px solid rgba(242,199,115,.6);
            color: #f4cc80;
            font-size: 10.5px;
            font-weight: 800;
        }

        /* Core Streamlit Widgets */
        h1, h2, h3 { color: #eef7fb; letter-spacing: -.02em; }
        p, label, .stMarkdown { color: #dce8ef; }
        .stCaption, [data-testid="stCaptionContainer"] { color: var(--fk-muted); }
        hr { border-color: var(--fk-border); }
        a { color: #67e2d1; }

        [data-testid="stVerticalBlockBorderWrapper"] {
            border-color: var(--fk-border);
            border-radius: 14px;
            background: linear-gradient(155deg, rgba(16,35,51,.94), rgba(11,26,40,.94));
            box-shadow: 0 8px 22px rgba(0,0,0,.16);
        }
        [data-testid="stMetric"] {
            padding: 13px 15px 11px;
            border: 1px solid var(--fk-border);
            border-radius: 12px;
            background: linear-gradient(150deg, rgba(19,42,60,.96), rgba(13,30,45,.96));
            box-shadow: 0 6px 16px rgba(0,0,0,.14);
            min-height: 82px;
        }
        [data-testid="stMetricLabel"] {
            color: #96b0c0;
            font-size: 11px;
            font-weight: 620;
        }
        [data-testid="stMetricValue"] {
            color: #f3fbff;
            font-size: 1.38rem;
            font-weight: 740;
            letter-spacing: -.03em;
        }
        [data-testid="stMetricDelta"] { font-size: 11px; }

        div[data-baseweb="input"] > div,
        div[data-baseweb="select"] > div,
        div[data-baseweb="textarea"] > div {
            border-color: #27465b;
            border-radius: 9px;
            background: #0f2436;
            color: #edf7fb;
            transition: border-color .15s ease, box-shadow .15s ease;
        }
        div[data-baseweb="input"] > div:focus-within,
        div[data-baseweb="select"] > div:focus-within,
        div[data-baseweb="textarea"] > div:focus-within {
            border-color: #36c9b5;
            box-shadow: 0 0 0 2.5px rgba(42,212,193,.15);
        }
        div[data-baseweb="input"] input,
        div[data-baseweb="textarea"] textarea,
        div[data-baseweb="select"] div,
        div[data-baseweb="select"] input {
            color: #edf7fb !important;
            caret-color: #5ee6d4;
        }
        [data-testid="stNumberInput"] label,
        [data-testid="stTextInput"] label,
        [data-testid="stSelectbox"] label,
        [data-testid="stCheckbox"] label,
        [data-testid="stTextArea"] label {
            color: #b1c6d4;
            font-size: 11.5px;
            font-weight: 620;
        }
        [data-baseweb="popover"], [role="listbox"] {
            background: #122a3c;
            color: #edf7fb;
        }
        [role="option"] { color: #e4eff5; }

        .stButton > button, .stDownloadButton > button {
            border-radius: 10px;
            min-height: 40px;
            padding: 0 15px;
            font-weight: 650;
            background: #132b3e;
            color: #e6f3f8;
            border: 1px solid #28485d;
            transition: transform .14s ease, box-shadow .14s ease, border-color .14s ease;
        }
        .stButton > button:hover, .stDownloadButton > button:hover {
            transform: translateY(-1px);
            border-color: #42b5a8;
            box-shadow: 0 6px 16px rgba(0,0,0,.22);
        }
        .stButton > button[kind="primary"], .stDownloadButton > button[kind="primary"] {
            background: linear-gradient(135deg, #1bb39e, #127f84);
            border-color: #3bd8c3;
            color: #f6fffd;
            box-shadow: 0 6px 18px rgba(24,168,154,.24);
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 6px;
            border-bottom: 1px solid var(--fk-border);
            padding-bottom: 6px;
        }
        .stTabs [data-baseweb="tab"] {
            height: 36px;
            padding: 0 14px;
            border-radius: 8px;
            background: rgba(16,37,54,.84);
            color: #9cb4c3;
            border: 1px solid var(--fk-border);
            font-size: 12px;
            font-weight: 640;
        }
        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, #13424f, #14605e) !important;
            color: #a9f7e9 !important;
            border-color: #2f8c86 !important;
        }
        [data-testid="stAlert"] {
            border-radius: 11px;
            background: rgba(25,46,63,.88);
            border-color: #2e5066;
            color: #dcebf2;
        }
        [data-testid="stAlert"] p { color: #dcebf2; }
        [data-testid="stDataFrame"], [data-testid="stTable"] {
            border: 1px solid var(--fk-border);
            border-radius: 11px;
            overflow: hidden;
            background: #0f2436;
        }

        /* Utilization Gauge Bar */
        .fk-util-wrap {
            padding: 11px 14px;
            border: 1px solid var(--fk-border);
            border-radius: 11px;
            background: rgba(13,30,45,.88);
            margin: 6px 0 10px;
        }
        .fk-util-head {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 8px;
            margin-bottom: 7px;
            font-size: 12px;
        }
        .fk-util-label { color: #dceaf2; font-weight: 660; }
        .fk-util-badge {
            padding: 2px 8px;
            border-radius: 99px;
            font-size: 10px;
            font-weight: 760;
            letter-spacing: .05em;
        }
        .fk-util-pass {
            background: rgba(52,211,153,.15);
            color: #6ee7b7;
            border: 1px solid rgba(52,211,153,.35);
        }
        .fk-util-warn {
            background: rgba(245,158,11,.16);
            color: #fcd34d;
            border: 1px solid rgba(245,158,11,.36);
        }
        .fk-util-fail {
            background: rgba(248,113,113,.16);
            color: #fca5a5;
            border: 1px solid rgba(248,113,113,.38);
        }
        .fk-util-track {
            width: 100%;
            height: 7px;
            border-radius: 99px;
            background: #173044;
            overflow: hidden;
        }
        .fk-util-fill {
            height: 100%;
            border-radius: 99px;
            transition: width .25s ease;
        }
        .fk-util-sub {
            color: var(--fk-muted);
            font-size: 11px;
            margin-top: 6px;
        }

        /* Diagram Cards & Engineering SVGs */
        .fk-diagram-card {
            overflow: hidden;
            border: 1px solid #224457;
            border-radius: 14px;
            background:
                radial-gradient(ellipse at 92% 0%, rgba(32,143,141,.13), transparent 42%),
                linear-gradient(155deg, #0f2436, #0a1b2a 78%);
            box-shadow: 0 12px 28px rgba(0,0,0,.20);
            padding: 15px 16px 12px;
            margin: 12px 0 14px;
        }
        .fk-diagram-head {
            display: flex;
            align-items: flex-start;
            justify-content: space-between;
            gap: 12px;
            margin-bottom: 8px;
        }
        .fk-diagram-title { color: #ebf7fb; font-weight: 740; font-size: 13px; }
        .fk-diagram-subtitle { color: var(--fk-muted); font-size: 10.5px; margin-top: 2px; }
        .fk-diagram-tag {
            flex: 0 0 auto;
            border: 1px solid rgba(69,204,187,.28);
            color: #8cece0;
            background: rgba(35,160,146,.13);
            padding: 4px 8px;
            border-radius: 99px;
            font-size: 9px;
            font-weight: 760;
            letter-spacing: .06em;
        }
        .fk-diagram-svg { display: block; width: 100%; height: auto; }
        .fk-diagram-note { color: #7e97a8; font-size: 9.5px; margin-top: 6px; }
        .fk-svg-label { font: 10.5px Inter, sans-serif; fill: #b8cdd8; }
        .fk-svg-small { font: 9px Inter, sans-serif; fill: #849eb0; }
        .fk-svg-strong { font: 11px Inter, sans-serif; fill: #e3f4f7; font-weight: 700; }
        .fk-svg-load {
            stroke: #34d6c2;
            stroke-width: 2;
            stroke-linecap: round;
            stroke-dasharray: 6 6;
            animation: fk-flow 1.8s linear infinite;
        }
        .fk-svg-deflection {
            fill: none;
            stroke: #f5a642;
            stroke-width: 2.5;
            stroke-linecap: round;
        }
        .fk-support { fill: #183448; stroke: #8fb0c2; stroke-width: 1.5; }
        .fk-dimension { fill: none; stroke: #7fa0b2; stroke-width: 1; }

        /* Report Preview & Workflow */
        .fk-workflow {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 10px;
            margin: 4px 0 16px;
        }
        .fk-workflow-step {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 11px 14px;
            border: 1px solid var(--fk-border);
            border-radius: 12px;
            background: linear-gradient(145deg, #102638, #0c1d2d);
        }
        .fk-workflow-num {
            display: flex;
            align-items: center;
            justify-content: center;
            flex: 0 0 28px;
            width: 28px;
            height: 28px;
            border-radius: 8px;
            color: #7eeadc;
            background: rgba(42,212,193,.15);
            font-size: 11px;
            font-weight: 800;
        }
        .fk-workflow-label { font-size: 12px; font-weight: 720; color: #e6f3f8; }
        .fk-workflow-desc { font-size: 10px; color: var(--fk-muted); margin-top: 1px; }
        .fk-report-small-stat {
            border: 1px solid var(--fk-border);
            border-radius: 12px;
            padding: 11px 13px;
            background: linear-gradient(145deg, #102739, #0c1f30);
        }
        .fk-report-small-stat span { display: block; color: var(--fk-muted); font-size: 9.5px; }
        .fk-report-small-stat strong {
            display: block;
            color: #eef9fc;
            font-size: 15px;
            margin-top: 3px;
        }
        .fk-report-card {
            position: relative;
            overflow: hidden;
            border: 1px solid rgba(110,198,192,.28);
            border-radius: 18px;
            padding: 18px;
            background:
                radial-gradient(circle at 90% 4%, rgba(42,212,193,.20), transparent 38%),
                linear-gradient(145deg, #0d2234, #103748 68%, #105054);
            box-shadow: 0 16px 36px rgba(0,0,0,.24);
            color: #f3fbff;
            margin-bottom: 12px;
        }
        .fk-report-topline {
            display: flex;
            justify-content: space-between;
            align-items: center;
            color: #85dcd0;
            font-size: 9.5px;
            font-weight: 800;
            letter-spacing: .12em;
        }
        .fk-live-dot {
            display: inline-block;
            width: 7px;
            height: 7px;
            border-radius: 50%;
            background: #55edc7;
            margin-right: 6px;
            box-shadow: 0 0 10px #55edc7;
        }
        .fk-report-title {
            font-size: 18px;
            line-height: 1.24;
            font-weight: 780;
            color: #f5fcff;
            margin: 12px 0 4px;
        }
        .fk-report-meta { color: #acc6d2; font-size: 11px; margin-bottom: 14px; }
        .fk-report-paper {
            width: 90%;
            margin: 0 auto;
            padding: 14px 16px;
            border-radius: 8px;
            background: linear-gradient(145deg, #ffffff, #eef5f8);
            color: #162b3f;
            box-shadow: 0 14px 32px rgba(0,0,0,.32);
        }
        .fk-paper-brand {
            font-size: 7.5px; font-weight: 900; letter-spacing: .16em; color: #13827b;
        }
        .fk-paper-heading { font-size: 12px; font-weight: 800; margin: 8px 0 2px; color: #152b3f; }
        .fk-paper-copy { font-size: 8px; color: #5b7183; margin-bottom: 8px; }
        .fk-paper-rule { height: 1px; background: #d6e2e8; margin: 7px 0; }
        .fk-report-status {
            display: flex;
            justify-content: space-between;
            gap: 10px;
            margin-top: 14px;
            padding: 9px 12px;
            border-radius: 10px;
            border: 1px solid rgba(154,222,213,.2);
            background: rgba(225,255,250,.07);
            font-size: 10px;
            color: #c7dfe5;
        }
        .fk-report-status strong { color: #8ef0d8; }
        .fk-checklist-item {
            display: flex;
            align-items: center;
            gap: 9px;
            font-size: 12.5px;
            color: #d6e6ef;
            padding: 3px 0;
        }
        .fk-checklist-star { color: #36d5c1; font-size: 14px; }

        @keyframes fk-flow { to { stroke-dashoffset: -48; } }
        @media (max-width: 800px) {
            .fk-page-header { padding: 16px 18px; }
            .fk-hero-art { display: none; }
            .fk-workflow { grid-template-columns: 1fr; }
            .fk-diagram-tag { display: none; }
        }
        @media (prefers-reduced-motion: reduce) {
            .fk-hero-flow, .fk-svg-load { animation: none !important; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.markdown(
        """
        <div class="fk-sidebar-brand">
            <div class="fk-monogram">FK</div>
            <div>
                <div class="fk-brand-name">FacadeKit</div>
                <div class="fk-brand-caption">Facade engineering workbench</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(title: str, subtitle: str, section: str = "ENGINEERING WORKSPACE") -> None:
    """Render a compact, precision-instrument banner for each page."""
    st.markdown(
        f"""
        <div class="fk-page-header">
            <div class="fk-eyebrow"><span class="fk-eyebrow-dot"></span>{escape(section)}</div>
            <div class="fk-heading-row">
                <div class="fk-heading-copy">
                    <h1 class="fk-page-title">{escape(title)}</h1>
                    <p class="fk-page-subtitle">{escape(subtitle)}</p>
                </div>
                <svg class="fk-hero-art" viewBox="0 0 260 118" role="img"
                     aria-label="Curtain wall elevation with airflow lines">
                    <defs>
                        <linearGradient id="fk-hero-pane" x1="0" y1="0" x2="1" y2="1">
                            <stop offset="0" stop-color="#a8f0e6" stop-opacity=".35"/>
                            <stop offset="1" stop-color="#1c616d" stop-opacity=".22"/>
                        </linearGradient>
                    </defs>
                    <path d="M84 12 L242 4 L242 104 L84 114 Z"
                          fill="url(#fk-hero-pane)" stroke="#62cfc1" stroke-width="1.6"/>
                    <path class="fk-hero-mullion"
                          d="M124 10 V111 M164 8 V109 M204 6 V106
                             M84 46 L242 38 M84 80 L242 72"/>
                    <path class="fk-hero-flow"
                          d="M6 28 C30 16 52 22 76 34
                             M4 60 C30 48 54 54 76 66
                             M8 92 C32 80 54 86 76 98"/>
                </svg>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_section_heading(title: str, subtitle: str = "", kicker: str = "CALCULATION") -> None:
    """Render a compact heading for a section within a page."""
    st.markdown(
        f"""
        <div class="fk-section-heading">
            <div class="fk-section-kicker">{escape(kicker)}</div>
            <h2 class="fk-section-title">{escape(title)}</h2>
            <p class="fk-section-caption">{escape(subtitle)}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_engineering_notice(message: str) -> None:
    """Render a compact engineering caution banner."""
    st.html(
        f"""
        <div class="fk-engineering-notice">
            <span class="fk-notice-mark">!</span>
            <span>{escape(message)}</span>
        </div>
        """
    )


def render_utilization_bar(
    label: str,
    utilization_pct: float,
    detail: str,
    passes: bool,
) -> None:
    """Render a colour-coded engineering utilization progress bar."""
    pct = max(0.0, float(utilization_pct))
    width_pct = min(100.0, pct)
    if not passes or pct > 100.0:
        badge_cls, badge_txt, fill_bg = (
            "fk-util-fail",
            f"EXCEEDS · {pct:.1f}%",
            "linear-gradient(90deg, #f87171, #ef4444)",
        )
    elif pct >= 85.0:
        badge_cls, badge_txt, fill_bg = (
            "fk-util-warn",
            f"NEAR LIMIT · {pct:.1f}%",
            "linear-gradient(90deg, #f59e0b, #fbbf24)",
        )
    else:
        badge_cls, badge_txt, fill_bg = (
            "fk-util-pass",
            f"PASS · {pct:.1f}%",
            "linear-gradient(90deg, #1bb39e, #34d399)",
        )
    st.html(
        f"""
        <div class="fk-util-wrap">
            <div class="fk-util-head">
                <span class="fk-util-label">{escape(label)}</span>
                <span class="fk-util-badge {badge_cls}">{badge_txt}</span>
            </div>
            <div class="fk-util-track">
                <div class="fk-util-fill"
                     style="width:{width_pct:.1f}%;background:{fill_bg};"></div>
            </div>
            <div class="fk-util-sub">{escape(detail)}</div>
        </div>
        """
    )


def _diagram_card(
    title: str,
    subtitle: str,
    svg: str,
    tag: str = "ENGINEERING DIAGRAM",
    note: str = "Computed from active inputs — independently verify before design use.",
) -> None:
    """Render a labelled SVG diagram inside a dark engineering card."""
    compact_svg = " ".join(line.strip() for line in svg.splitlines() if line.strip())
    st.markdown(
        '<div class="fk-diagram-card">'
        '<div class="fk-diagram-head">'
        f'<div><div class="fk-diagram-title">{escape(title)}</div>'
        f'<div class="fk-diagram-subtitle">{escape(subtitle)}</div></div>'
        f'<div class="fk-diagram-tag">{escape(tag)}</div>'
        "</div>"
        f"{compact_svg}"
        f'<div class="fk-diagram-note">{escape(note)}</div>'
        "</div>",
        unsafe_allow_html=True,
    )


def render_wind_facade_visual(
    net_pressure_pa: float,
    tributary_width_m: float | None = None,
    line_load_kn_m: float | None = None,
) -> None:
    """Show a dark-harmonized facade elevation with directional wind-flow cues."""
    inward = net_pressure_pa >= 0
    direction = "INWARD PRESSURE (+)" if inward else "OUTWARD SUCTION (-)"
    accent = "#34d6c2" if inward else "#f59e0b"
    if inward:
        arrows = "".join(
            f'<path class="fk-svg-load" style="stroke:{accent}" '
            f'd="M{34 + i * 4} {y} H294" marker-end="url(#fk-wind-arrow)"/>'
            for i, y in enumerate((58, 98, 138))
        )
    else:
        arrows = "".join(
            f'<path class="fk-svg-load" style="stroke:{accent}" '
            f'd="M294 {y} H34" marker-end="url(#fk-wind-arrow)"/>'
            for y in (58, 98, 138)
        )
    trib_text = (
        f"Tributary width: {tributary_width_m:.2f} m · Line load: {line_load_kn_m:,.3f} kN/m"
        if tributary_width_m is not None and line_load_kn_m is not None
        else "Glazing + mullion elevation"
    )
    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 720 198" role="img"
         aria-label="Facade elevation with {direction.lower()} arrows">
      <defs>
        <linearGradient id="fk-wind-glass" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#194257"/><stop offset="1" stop-color="#102a3d"/>
        </linearGradient>
        <marker id="fk-wind-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3"
                orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="{accent}"
                stroke-width="1.4"/></marker>
      </defs>
      <rect x="330" y="22" width="320" height="146" rx="5" fill="url(#fk-wind-glass)"
            stroke="#4e8a9c" stroke-width="2"/>
      <rect x="450" y="22" width="80" height="146" fill="rgba(42,212,193,.12)"
            stroke="#34d6c2" stroke-width="1.2" stroke-dasharray="4 3"/>
      <path d="M410 22 V168 M490 22 V168 M570 22 V168 M330 71 H650 M330 120 H650"
            stroke="#3e6d82" stroke-width="1.6"/>
      {arrows}
      <text x="38" y="26" class="fk-svg-strong" fill="{accent}">{direction}</text>
      <text x="38" y="178" class="fk-svg-label">Net pressure: {net_pressure_pa:,.1f} Pa</text>
      <text x="490" y="186" text-anchor="middle" class="fk-svg-small">{escape(trib_text)}</text>
    </svg>
    """
    _diagram_card(
        "Facade wind-action schematic",
        "Shaded band marks one mullion tributary strip; arrows show net pressure sign.",
        svg,
        direction,
    )


def render_section_visual(
    shape: str,
    width_mm: float,
    height_mm: float,
    thickness_mm: float,
    label: str = "SECTION IDEALISATION",
    flange_mm: float | None = None,
    web_mm: float | None = None,
) -> None:
    """Render a true-to-scale proportional SVG cross-section with centroid axes."""
    w = max(float(width_mm), 0.1)
    h = max(float(height_mm), 0.1)
    t = max(float(thickness_mm), 0.1)
    tf = max(float(flange_mm if flange_mm is not None else t), 0.1)
    tw = max(float(web_mm if web_mm is not None else t), 0.1)

    max_draw_w, max_draw_h = 240.0, 140.0
    scale = min(max_draw_w / w, max_draw_h / h)
    dw, dh = w * scale, h * scale
    cx, cy = 360.0, 108.0
    x0, y0 = cx - dw / 2.0, cy - dh / 2.0
    shape_low = shape.lower()

    if "i-section" in shape_low:
        ft_px = max(3.0, min(dh * 0.42, tf * scale))
        wt_px = max(3.0, min(dw * 0.85, tw * scale))
        wx = cx - wt_px / 2.0
        body_svg = (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{dw:.1f}" height="{ft_px:.1f}" '
            'fill="url(#fk-sec-metal)" stroke="#7ce6d7" stroke-width="1.4"/>'
            f'<rect x="{x0:.1f}" y="{y0 + dh - ft_px:.1f}" width="{dw:.1f}" '
            f'height="{ft_px:.1f}" fill="url(#fk-sec-metal)" stroke="#7ce6d7" stroke-width="1.4"/>'
            f'<rect x="{wx:.1f}" y="{y0 + ft_px:.1f}" width="{wt_px:.1f}" '
            f'height="{dh - 2 * ft_px:.1f}" fill="url(#fk-sec-metal)" '
            'stroke="#7ce6d7" stroke-width="1.4"/>'
        )
        dim_detail = f"tf {tf:g} mm · tw {tw:g} mm"
    elif "c-channel" in shape_low:
        ft_px = max(3.0, min(dh * 0.42, tf * scale))
        wt_px = max(3.0, min(dw * 0.85, tw * scale))
        body_svg = (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{dw:.1f}" height="{ft_px:.1f}" '
            'fill="url(#fk-sec-metal)" stroke="#7ce6d7" stroke-width="1.4"/>'
            f'<rect x="{x0:.1f}" y="{y0 + dh - ft_px:.1f}" width="{dw:.1f}" '
            f'height="{ft_px:.1f}" fill="url(#fk-sec-metal)" stroke="#7ce6d7" stroke-width="1.4"/>'
            f'<rect x="{x0:.1f}" y="{y0 + ft_px:.1f}" width="{wt_px:.1f}" '
            f'height="{dh - 2 * ft_px:.1f}" fill="url(#fk-sec-metal)" '
            'stroke="#7ce6d7" stroke-width="1.4"/>'
        )
        dim_detail = f"tf {tf:g} mm · tw {tw:g} mm"
    elif "rhs" in shape_low or "hollow" in shape_low:
        t_px = max(2.5, min(min(dw, dh) * 0.42, t * scale))
        body_svg = (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{dw:.1f}" height="{dh:.1f}" rx="2" '
            'fill="url(#fk-sec-metal)" stroke="#7ce6d7" stroke-width="1.5"/>'
            f'<rect x="{x0 + t_px:.1f}" y="{y0 + t_px:.1f}" '
            f'width="{max(2.0, dw - 2 * t_px):.1f}" height="{max(2.0, dh - 2 * t_px):.1f}" '
            'fill="#0c1f30" stroke="#5aa9a5" stroke-width="1.1"/>'
        )
        dim_detail = f"t {t:g} mm"
    else:
        body_svg = (
            f'<rect x="{x0:.1f}" y="{y0:.1f}" width="{dw:.1f}" height="{dh:.1f}" rx="2" '
            'fill="url(#fk-sec-metal)" stroke="#7ce6d7" stroke-width="1.5"/>'
        )
        dim_detail = "Solid"

    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 720 218" role="img"
         aria-label="Proportional cross-section for {escape(shape)}">
      <defs>
        <linearGradient id="fk-sec-metal" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#3ba8a0"/>
          <stop offset="1" stop-color="#1e6274"/>
        </linearGradient>
      </defs>
      <line x1="170" y1="{cy:.1f}" x2="550" y2="{cy:.1f}"
            stroke="#365c72" stroke-width="1" stroke-dasharray="5 4"/>
      <line x1="{cx:.1f}" y1="22" x2="{cx:.1f}" y2="196"
            stroke="#365c72" stroke-width="1" stroke-dasharray="5 4"/>
      {body_svg}
      <circle cx="{cx:.1f}" cy="{cy:.1f}" r="3" fill="#f5b942"/>
      <text x="{x0 + dw + 14:.1f}" y="{cy + 4:.1f}" class="fk-svg-label">H = {h:g} mm</text>
      <text x="{cx:.1f}" y="{y0 - 10:.1f}" text-anchor="middle" class="fk-svg-label">
        W = {w:g} mm
      </text>
      <text x="556" y="{cy + 3:.1f}" class="fk-svg-small">x-axis</text>
      <text x="{cx + 6:.1f}" y="26" class="fk-svg-small">y-axis</text>
      <text x="360" y="210" text-anchor="middle" class="fk-svg-small">
        {escape(shape)} · {escape(dim_detail)} · {escape(label)}
      </text>
    </svg>
    """
    _diagram_card(
        "True-to-scale cross-section",
        "Drawn proportionally to entered width, height, and thickness with centroidal axes.",
        svg,
        "PROPORTIONAL SVG",
        note="Corner fillets and extrusion tolerances are omitted in the idealised geometry.",
    )


def render_beam_diagrams(
    profile: BeamProfile,
    span_m: float,
    model: str,
    udl_kn_m: float = 0.0,
    point_load_kn: float = 0.0,
    point_load_pos_m: float | None = None,
) -> None:
    """Render true analytical Shear (SFD), Moment (BMD), and Deflection SVG plots."""
    xs = profile.x_m
    vs = [v / 1_000.0 for v in profile.shear_n]
    ms = [m / 1_000.0 for m in profile.moment_nm]
    ws = [w * 1_000.0 for w in profile.deflection_m]

    x_left, x_right = 76.0, 672.0
    plot_w = x_right - x_left

    def sx(x: float) -> float:
        return x_left + (x / span_m) * plot_w if span_m > 0 else x_left

    def build_panel(
        values: list[float],
        y_top: float,
        height: float,
        title: str,
        unit: str,
        stroke: str,
        fill: str,
        invert: bool = False,
    ) -> str:
        v_max = max((abs(v) for v in values), default=0.0)
        y_mid = y_top + height / 2.0
        if v_max == 0.0:
            y_zero = y_mid
            pts = [(sx(x), y_zero) for x in xs]
        else:
            if all(v >= -1e-12 for v in values):
                y_zero = y_top + 10.0 if invert else y_top + height - 10.0
                usable = height - 20.0
                pts = [
                    (
                        sx(x),
                        y_zero + (v / v_max) * usable
                        if invert
                        else y_zero - (v / v_max) * usable,
                    )
                    for x, v in zip(xs, values, strict=True)
                ]
            elif all(v <= 1e-12 for v in values):
                y_zero = y_top + 10.0
                usable = height - 20.0
                pts = [
                    (sx(x), y_zero + (abs(v) / v_max) * usable)
                    for x, v in zip(xs, values, strict=True)
                ]
            else:
                y_zero = y_mid
                usable = (height / 2.0) - 10.0
                pts = [
                    (sx(x), y_zero - (v / v_max) * usable)
                    for x, v in zip(xs, values, strict=True)
                ]

        poly_pts = " ".join(f"{px:.1f},{py:.1f}" for px, py in pts)
        area_pts = f"{x_left:.1f},{y_zero:.1f} {poly_pts} {x_right:.1f},{y_zero:.1f}"

        peak_idx = max(range(len(values)), key=lambda i: abs(values[i]))
        peak_x, peak_y = pts[peak_idx]
        peak_val = values[peak_idx]
        peak_x_m = xs[peak_idx]
        label_y = peak_y - 7 if peak_y > y_top + 18 else peak_y + 13
        label_anchor = "middle"
        if peak_x > x_right - 70:
            label_anchor = "end"
        elif peak_x < x_left + 70:
            label_anchor = "start"

        return (
            f'<rect x="{x_left:.1f}" y="{y_top:.1f}" width="{plot_w:.1f}" height="{height:.1f}" '
            'rx="6" fill="rgba(7,17,28,.55)" stroke="#1d394d" stroke-width="1"/>'
            f'<line x1="{x_left:.1f}" y1="{y_zero:.1f}" x2="{x_right:.1f}" y2="{y_zero:.1f}" '
            'stroke="#385b70" stroke-width="1" stroke-dasharray="4 3"/>'
            f'<polygon points="{area_pts}" fill="{fill}"/>'
            f'<polyline points="{poly_pts}" fill="none" stroke="{stroke}" stroke-width="2.2"/>'
            f'<circle cx="{peak_x:.1f}" cy="{peak_y:.1f}" r="3.5" fill="{stroke}"/>'
            f'<text x="{x_left - 8:.1f}" y="{y_top + 15:.1f}" text-anchor="end" '
            f'class="fk-svg-strong">{escape(title)}</text>'
            f'<text x="{x_left - 8:.1f}" y="{y_top + 28:.1f}" text-anchor="end" '
            f'class="fk-svg-small">({escape(unit)})</text>'
            f'<text x="{peak_x:.1f}" y="{label_y:.1f}" text-anchor="{label_anchor}" '
            f'class="fk-svg-small" fill="{stroke}">'
            f'Peak {peak_val:+.2f} {escape(unit)} @ {peak_x_m:.2f} m</text>'
        )

    sfd = build_panel(vs, 16, 78, "Shear V", "kN", "#34d6c2", "rgba(52,214,194,.16)")
    bmd = build_panel(ms, 106, 78, "Moment M", "kN·m", "#60a5fa", "rgba(96,165,250,.17)")
    defl = build_panel(
        ws, 196, 78, "Deflect δ", "mm", "#f5a642", "rgba(245,166,66,.16)", invert=True
    )

    pt_marker = ""
    if point_load_kn > 0 and point_load_pos_m is not None:
        px = sx(point_load_pos_m)
        pt_marker = (
            f'<line x1="{px:.1f}" y1="16" x2="{px:.1f}" y2="274" '
            'stroke="rgba(248,113,113,.45)" stroke-width="1.2" stroke-dasharray="3 3"/>'
        )

    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 700 296" role="img"
         aria-label="Analytical shear, bending moment, and deflection diagrams">
      {sfd}{bmd}{defl}{pt_marker}
      <text x="{x_left:.1f}" y="290" class="fk-svg-small">x = 0.00 m</text>
      <text x="{(x_left + x_right) / 2:.1f}" y="290" text-anchor="middle" class="fk-svg-small">
        {escape(model)} · L = {span_m:g} m · UDL = {udl_kn_m:g} kN/m · P = {point_load_kn:g} kN
      </text>
      <text x="{x_right:.1f}" y="290" text-anchor="end" class="fk-svg-small">
        x = {span_m:g} m
      </text>
    </svg>
    """
    _diagram_card(
        "Analytical SFD · BMD · Deflection diagrams",
        "Exact Euler-Bernoulli distributions along span with peak annotations.",
        svg,
        "SFD · BMD · δ(x)",
    )


def render_beam_visual(
    span_m: float,
    model: str,
    max_deflection_mm: float,
    udl_kn_m: float = 0.0,
    point_load_kn: float = 0.0,
    point_load_pos_m: float | None = None,
) -> None:
    """Draw a schematic beam with supports, loads, and deflection cue."""
    x0, x1 = 110.0, 620.0
    beam_y = 92.0
    amplitude = min(32.0, max(5.0, abs(max_deflection_mm) * 2.0))
    is_cantilever = "cantilever" in model.lower()
    fixed = (
        '<path d="M96 48 V136 M86 54 L96 62 M86 70 L96 78 M86 86 L96 94 '
        'M86 102 L96 110 M86 118 L96 126" stroke="#7c9db0" stroke-width="2" fill="none"/>'
        if is_cantilever
        else ""
    )
    supports = (
        ""
        if is_cantilever
        else (
            f'<path d="M{x0} {beam_y + 3:.1f} l-14 22 h28 z M{x1} {beam_y + 3:.1f} '
            f'l-14 22 h28 z" class="fk-support"/>'
        )
    )
    udl = (
        "".join(
            f'<path class="fk-svg-load" d="M{x0 + i * 51:.1f} 32 V{beam_y - 8:.1f}" '
            'marker-end="url(#fk-beam-arrow)"/>'
            for i in range(11)
        )
        if udl_kn_m > 0
        else ""
    )
    frac = (
        min(1.0, max(0.0, point_load_pos_m / span_m))
        if (point_load_pos_m is not None and span_m > 0)
        else (1.0 if is_cantilever else 0.5)
    )
    point_x = x0 + (x1 - x0) * frac
    point = (
        f'<path class="fk-svg-load" style="stroke:#f87171" '
        f'd="M{point_x:.1f} 20 V{beam_y - 8:.1f}" marker-end="url(#fk-pt-arrow)"/>'
        if point_load_kn > 0
        else ""
    )
    deflection_path = (
        f"M{x0} {beam_y} Q{x0 + 180} {beam_y + amplitude * 0.8:.1f} {x1} {beam_y + amplitude:.1f}"
        if is_cantilever
        else f"M{x0} {beam_y} Q{(x0 + x1) / 2:.1f} {beam_y + amplitude * 1.9:.1f} {x1} {beam_y}"
    )
    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 720 180" role="img"
         aria-label="{escape(model)} beam load schematic">
      <defs>
        <marker id="fk-beam-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3"
                orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#34d6c2"
                stroke-width="1.3"/></marker>
        <marker id="fk-pt-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3"
                orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#f87171"
                stroke-width="1.4"/></marker>
      </defs>
      {fixed}{supports}
      <path d="M{x0} {beam_y} H{x1}" stroke="#4e8099" stroke-width="6" stroke-linecap="round"/>
      {udl}{point}
      <path d="{deflection_path}" class="fk-svg-deflection" stroke-dasharray="6 5"/>
      <text x="360" y="152" text-anchor="middle" class="fk-svg-label">
        Max deflection: {max_deflection_mm:.2f} mm · Span = {span_m:g} m · {escape(model)}
      </text>
    </svg>
    """
    _diagram_card(
        "Member load & support schematic",
        "Shows support condition, UDL, point load position, and exaggerated deflected shape.",
        svg,
        "LOAD SCHEMATIC",
    )


def render_continuous_beam_visual(span_count: int, max_deflection_mm: float) -> None:
    """Draw a multi-span continuous beam schematic."""
    count = max(2, min(int(span_count), 5))
    x0, x1, y = 58.0, 662.0, 88.0
    step = (x1 - x0) / count
    supports = "".join(
        f'<path d="M{x0 + i * step:.1f} {y + 3:.1f} l-11 20 h22 z" class="fk-support"/>'
        f'<text x="{x0 + i * step:.1f}" y="{y + 38:.1f}" text-anchor="middle" '
        f'class="fk-svg-small">S{i + 1}</text>'
        for i in range(count + 1)
    )
    loads = "".join(
        f'<path class="fk-svg-load" d="M{x0 + 22 + i * step * 0.5:.1f} 26 V{y - 8:.1f}" '
        'marker-end="url(#fk-cont-arrow)"/>'
        for i in range(count * 2)
    )
    curves = " ".join(
        f"M{x0 + i * step:.1f} {y:.1f} Q{x0 + (i + 0.5) * step:.1f} {y + 20:.1f} "
        f"{x0 + (i + 1) * step:.1f} {y:.1f}"
        for i in range(count)
    )
    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 720 166" role="img"
         aria-label="{count}-span continuous beam schematic">
      <defs>
        <marker id="fk-cont-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3"
                orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#34d6c2"
                stroke-width="1.3"/></marker>
      </defs>
      {supports}
      <path d="M{x0} {y} H{x1}" stroke="#4e8099" stroke-width="6" stroke-linecap="round"/>
      {loads}
      <path d="{curves}" class="fk-svg-deflection" stroke-dasharray="6 4"/>
      <text x="360" y="152" text-anchor="middle" class="fk-svg-label">
        {count}-span continuous member · Peak span deflection: {max_deflection_mm:.2f} mm
      </text>
    </svg>
    """
    _diagram_card(
        "Continuous mullion load path",
        "Multi-span arrangement with support indices matching the reaction summary.",
        svg,
        f"{count}-SPAN SYSTEM",
    )


def render_extrusion_process_visual(alloy: str, temper: str, thickness_mm: float) -> None:
    """Show a dark-harmonized aluminium extrusion visual alongside the selected grade."""
    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 720 182" role="img"
         aria-label="Aluminium extrusion illustration for {escape(alloy)} {escape(temper)}">
      <defs>
        <linearGradient id="fk-extrude-metal" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#3fb3a8"/><stop offset="1" stop-color="#1d5f72"/>
        </linearGradient>
        <marker id="fk-extrude-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3"
                orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#34d6c2"
                stroke-width="1.4"/></marker>
      </defs>
      <rect x="46" y="34" width="120" height="96" rx="9" fill="#132d41" stroke="#3c6d82"/>
      <rect x="60" y="48" width="92" height="68" rx="4" fill="#1b3f56" stroke="#5393a8"/>
      <rect x="86" y="64" width="40" height="36" fill="#0b1d2c"
            stroke="#76e3d3" stroke-width="2.5"/>
      <path d="M168 82 H228" stroke="#34d6c2" stroke-width="2.6"
            marker-end="url(#fk-extrude-arrow)"/>
      <rect x="234" y="56" width="368" height="52" rx="3" fill="url(#fk-extrude-metal)"
            stroke="#7ce7d8" stroke-width="1.6"/>
      <path d="M234 72 H602 M234 92 H602" stroke="rgba(225,255,250,.35)" stroke-width="1.5"/>
      <path d="M602 56 L652 68 V96 L602 108 Z" fill="#236b7c" stroke="#7ce7d8" stroke-width="1.5"/>
      <path d="M616 67 L640 73 V91 L616 97 Z" fill="#0b1d2c" stroke="#7ce7d8" stroke-width="1.3"/>
      <text x="106" y="150" text-anchor="middle" class="fk-svg-small">DIE PROFILE</text>
      <text x="418" y="42" text-anchor="middle" class="fk-svg-strong">
        ALUMINIUM {escape(alloy)}-{escape(temper)} EXTRUSION
      </text>
      <text x="418" y="138" text-anchor="middle" class="fk-svg-label">
        Selected wall / specimen thickness: {thickness_mm:g} mm
      </text>
    </svg>
    """
    _diagram_card(
        "Aluminium extrusion profile context",
        "Traceable minimum mechanical properties from AAC Extrusion Manual (Dec 2023).",
        svg,
        f"{alloy}-{temper}",
    )


def render_report_preview(
    project: str,
    report_title: str,
    calculation_type: str,
    input_count: int | None = None,
    result_count: int | None = None,
) -> None:
    """Render a live A4 engineering PDF preview card for the report builder."""
    project_text = escape(project or "Untitled project")
    title_text = escape(report_title or "Engineering calculation")
    calc_text = escape(calculation_type or "Calculation report")
    counts_text = (
        f"{input_count} inputs · {result_count} results"
        if input_count is not None and result_count is not None
        else "Inputs · Results · Assumptions"
    )
    st.markdown(
        f"""
        <div class="fk-report-card">
            <div class="fk-report-topline">
                <span><i class="fk-live-dot"></i>LIVE DOCUMENT PREVIEW</span>
                <span>A4 · PDF</span>
            </div>
            <div class="fk-report-title">{title_text}</div>
            <div class="fk-report-meta">{project_text} &nbsp;·&nbsp; {calc_text}</div>
            <div class="fk-report-paper">
                <div class="fk-paper-brand">FACADEKIT / ENGINEERING RECORD</div>
                <div class="fk-paper-heading">{title_text}</div>
                <div class="fk-paper-copy">{project_text} · {escape(counts_text)}</div>
                <div class="fk-paper-rule"></div>
                <div style="font-size:8px;font-weight:800;color:#145c63;">01 &nbsp; INPUTS</div>
                <div style="height:5px;width:85%;background:#d8e6ec;
                            border-radius:4px;margin-top:4px;"></div>
                <div style="height:5px;width:62%;background:#e4eef2;
                            border-radius:4px;margin-top:3px;"></div>
                <div class="fk-paper-rule"></div>
                <div style="font-size:8px;font-weight:800;color:#145c63;">
                    02 &nbsp; CALCULATED RESULTS
                </div>
                <div style="height:5px;width:78%;background:#c9e9e4;
                            border-radius:4px;margin-top:4px;"></div>
                <div style="height:5px;width:54%;background:#dceef0;
                            border-radius:4px;margin-top:3px;"></div>
                <div class="fk-paper-rule"></div>
                <div style="display:flex;justify-content:space-between;
                            font-size:7.5px;color:#5d7382;">
                    <span>SIGN-OFF BLOCK</span><span>ENGINEERING NOTICE</span>
                </div>
            </div>
            <div class="fk-report-status">
                <span>Report assembly</span><strong>READY TO EXPORT</strong>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_report_workflow() -> None:
    """Render the three-stage report preparation bar."""
    st.markdown(
        """
        <div class="fk-workflow">
            <div class="fk-workflow-step">
                <div class="fk-workflow-num">01</div>
                <div><div class="fk-workflow-label">Project identity</div>
                     <div class="fk-workflow-desc">Title, project &amp; calc type</div></div>
            </div>
            <div class="fk-workflow-step">
                <div class="fk-workflow-num">02</div>
                <div><div class="fk-workflow-label">Structured tables</div>
                     <div class="fk-workflow-desc">Edit tables or import data</div></div>
            </div>
            <div class="fk-workflow-step">
                <div class="fk-workflow-num">03</div>
                <div><div class="fk-workflow-label">Styled A4 PDF</div>
                     <div class="fk-workflow-desc">Branded record with sign-off block</div></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
