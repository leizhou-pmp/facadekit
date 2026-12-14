"""Shared visual system for FacadeKit's Streamlit pages."""

from __future__ import annotations

import streamlit as st


def apply_app_theme() -> None:
    """Apply a consistent, responsive visual system across all app pages."""
    st.markdown(
        """
        <style>
        :root {
            --fk-ink: #172536;
            --fk-muted: #68788a;
            --fk-line: #e3eaf1;
            --fk-brand: #167d78;
            --fk-brand-dark: #11635f;
            --fk-brand-soft: #eaf5f3;
            --fk-paper: #f5f8fb;
            --fk-white: #ffffff;
        }
        html, body, [class*="css"] {
            font-family: Inter, ui-sans-serif, system-ui, -apple-system,
                         BlinkMacSystemFont, "Segoe UI", sans-serif;
        }
        [data-testid="stAppViewContainer"] {
            background:
                radial-gradient(ellipse at 88% 0%, rgba(22,125,120,.055), transparent 30%),
                var(--fk-paper);
            color: var(--fk-ink);
        }
        [data-testid="stHeader"] {
            background: rgba(245,248,251,.82);
            backdrop-filter: blur(12px);
        }
        .block-container {
            max-width: 1460px;
            padding-top: 2.25rem;
            padding-bottom: 3.5rem;
        }
        section[data-testid="stSidebar"] {
            background: #fbfcfe;
            border-right: 1px solid var(--fk-line);
        }
        section[data-testid="stSidebar"] > div {
            padding-top: 1rem;
        }
        [data-testid="stSidebarNav"] {
            padding-top: .35rem;
        }
        [data-testid="stSidebarNav"] a {
            border-radius: 9px;
            margin: 2px 7px;
            min-height: 2.45rem;
            transition: background .16s ease, color .16s ease;
        }
        [data-testid="stSidebarNav"] a:hover {
            background: #edf5f5;
            color: var(--fk-brand-dark);
        }
        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background: var(--fk-brand-soft);
            color: var(--fk-brand-dark);
            font-weight: 650;
        }
        .fk-sidebar-brand {
            display: flex;
            align-items: center;
            gap: 11px;
            padding: 5px 9px 17px;
            margin: 0 7px 12px;
            border-bottom: 1px solid var(--fk-line);
        }
        .fk-monogram {
            display: flex;
            align-items: center;
            justify-content: center;
            width: 38px;
            height: 38px;
            border-radius: 12px;
            color: white;
            background: linear-gradient(145deg, #1c9188, #145d66);
            font-size: 13px;
            font-weight: 800;
            letter-spacing: -.04em;
            box-shadow: 0 5px 13px rgba(18,107,103,.2);
        }
        .fk-brand-name { color: var(--fk-ink); font-size: 15px; font-weight: 750; }
        .fk-brand-caption { color: var(--fk-muted); font-size: 10px; margin-top: 1px; }
        .fk-page-header {
            position: relative;
            overflow: hidden;
            padding: 25px 29px 24px;
            margin-bottom: 23px;
            border: 1px solid #e1e9ef;
            border-radius: 19px;
            background: linear-gradient(115deg, #fff 0%, #fff 62%, #f0f8f7 100%);
            box-shadow: 0 8px 26px rgba(26,48,68,.035);
        }
        .fk-page-header:after {
            content: "";
            position: absolute;
            width: 220px;
            height: 220px;
            border-radius: 50%;
            right: -78px;
            top: -118px;
            background: rgba(22,125,120,.055);
            pointer-events: none;
        }
        .fk-eyebrow {
            display: flex;
            align-items: center;
            gap: 8px;
            color: var(--fk-brand-dark);
            font-size: 10px;
            font-weight: 750;
            letter-spacing: .13em;
            text-transform: uppercase;
            margin-bottom: 10px;
        }
        .fk-eyebrow-dot {
            width: 7px; height: 7px; border-radius: 99px;
            background: #24988d; box-shadow: 0 0 0 4px #e5f3f0;
        }
        .fk-heading-row {
            display: flex;
            align-items: flex-end;
            justify-content: space-between;
            gap: 22px;
        }
        .fk-page-title {
            color: var(--fk-ink);
            font-size: clamp(26px, 3vw, 35px);
            line-height: 1.12;
            letter-spacing: -.045em;
            font-weight: 760;
            margin: 0;
        }
        .fk-page-subtitle {
            color: var(--fk-muted);
            font-size: 13px;
            line-height: 1.65;
            margin: 8px 0 0;
            max-width: 760px;
        }
        .fk-status-pill {
            z-index: 1;
            flex: 0 0 auto;
            padding: 7px 11px;
            border-radius: 99px;
            border: 1px solid #d7e9e5;
            background: rgba(234,245,243,.8);
            color: #176b65;
            font-size: 10px;
            font-weight: 750;
            letter-spacing: .08em;
        }
        .fk-section-heading { margin: 4px 0 13px; }
        .fk-section-kicker {
            color: var(--fk-brand);
            font-size: 10px;
            font-weight: 750;
            letter-spacing: .11em;
            text-transform: uppercase;
            margin-bottom: 4px;
        }
        .fk-section-title {
            color: var(--fk-ink);
            font-size: 19px;
            font-weight: 720;
            letter-spacing: -.025em;
            margin: 0;
        }
        .fk-section-caption {
            color: var(--fk-muted);
            font-size: 12px;
            margin: 5px 0 0;
            line-height: 1.55;
        }
        h1, h2, h3 { color: var(--fk-ink); letter-spacing: -.025em; }
        h2 { font-size: 1.22rem; font-weight: 720; }
        h3 { font-size: 1.03rem; font-weight: 700; }
        p, label, .stMarkdown { color: var(--fk-ink); }
        .stCaption, [data-testid="stCaptionContainer"] { color: var(--fk-muted); }
        [data-testid="stMetric"] {
            padding: 15px 16px 13px;
            border: 1px solid var(--fk-line);
            border-radius: 14px;
            background: var(--fk-white);
            box-shadow: 0 4px 14px rgba(27,48,68,.035);
            min-height: 94px;
        }
        [data-testid="stMetricLabel"] {
            color: var(--fk-muted);
            font-size: 11px;
            font-weight: 600;
        }
        [data-testid="stMetricValue"] {
            color: var(--fk-ink);
            font-size: 1.45rem;
            font-weight: 730;
            letter-spacing: -.035em;
        }
        [data-testid="stMetricDelta"] { font-size: 11px; }
        div[data-baseweb="input"] > div,
        div[data-baseweb="select"] > div,
        div[data-baseweb="textarea"] > div {
            border-color: #dce5ed;
            border-radius: 10px;
            background: #fff;
            transition: border-color .15s ease, box-shadow .15s ease;
        }
        div[data-baseweb="input"] > div:focus-within,
        div[data-baseweb="select"] > div:focus-within,
        div[data-baseweb="textarea"] > div:focus-within {
            border-color: #75aaa5;
            box-shadow: 0 0 0 3px rgba(22,125,120,.10);
        }
        [data-testid="stNumberInput"] label,
        [data-testid="stTextInput"] label,
        [data-testid="stSelectbox"] label,
        [data-testid="stCheckbox"] label,
        [data-testid="stTextArea"] label {
            color: #47596b;
            font-size: 11px;
            font-weight: 650;
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 7px;
            border-bottom: 1px solid var(--fk-line);
            padding-bottom: 7px;
        }
        .stTabs [data-baseweb="tab"] {
            height: 40px;
            padding: 0 15px;
            border-radius: 9px;
            background: rgba(255,255,255,.7);
            color: #5a6b7b;
            font-size: 12px;
            font-weight: 650;
        }
        .stTabs [aria-selected="true"] {
            background: var(--fk-brand-soft) !important;
            color: var(--fk-brand-dark) !important;
        }
        .stButton > button, .stDownloadButton > button {
            border-radius: 10px;
            min-height: 41px;
            padding: 0 17px;
            font-weight: 650;
            border: 1px solid #dce5ed;
            transition: transform .15s ease, box-shadow .15s ease;
        }
        .stButton > button:hover, .stDownloadButton > button:hover {
            transform: translateY(-1px);
            box-shadow: 0 5px 14px rgba(25,54,75,.09);
            border-color: #a8c9c4;
        }
        .stButton > button[kind="primary"] {
            background: var(--fk-brand);
            border-color: var(--fk-brand);
            color: white;
        }
        [data-testid="stAlert"] {
            border-radius: 12px;
            border: 1px solid rgba(181,145,56,.18);
        }
        [data-testid="stVerticalBlockBorderWrapper"] {
            border-color: var(--fk-line);
            border-radius: 15px;
            background: rgba(255,255,255,.78);
            box-shadow: 0 4px 16px rgba(25,49,69,.025);
        }
        [data-testid="stDataFrame"], [data-testid="stTable"] {
            border: 1px solid var(--fk-line);
            border-radius: 12px;
            overflow: hidden;
        }
        hr { border-color: var(--fk-line); }
        a { color: var(--fk-brand-dark); }
        @media (max-width: 800px) {
            .block-container { padding: 1.25rem 1rem 2.5rem; }
            .fk-page-header { padding: 20px 18px; border-radius: 15px; }
            .fk-heading-row { align-items: flex-start; flex-direction: column; gap: 12px; }
            .fk-status-pill { align-self: flex-start; }
            .stTabs [data-baseweb="tab"] { padding: 0 9px; font-size: 11px; }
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
                <div class="fk-brand-caption">Facade engineering workspace</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_page_header(title: str, subtitle: str, section: str = "ENGINEERING WORKSPACE") -> None:
    """Render the shared page banner."""
    st.markdown(
        f"""
        <div class="fk-page-header">
            <div class="fk-eyebrow"><span class="fk-eyebrow-dot"></span>{section}</div>
            <div class="fk-heading-row">
                <div>
                    <h1 class="fk-page-title">{title}</h1>
                    <p class="fk-page-subtitle">{subtitle}</p>
                </div>
                <div class="fk-status-pill">ALPHA · OPEN SOURCE</div>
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
            <div class="fk-section-kicker">{kicker}</div>
            <h2 class="fk-section-title">{title}</h2>
            <p class="fk-section-caption">{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
