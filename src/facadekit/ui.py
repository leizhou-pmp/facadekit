"""Shared visual system for FacadeKit's Streamlit pages."""

from __future__ import annotations

from html import escape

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

        .fk-page-header { min-height: 188px; }
        .fk-heading-row { position: relative; z-index: 2; padding-right: 260px; }
        .fk-hero-art {
            position: absolute; right: 2.5%; top: 6px; width: 270px;
            height: 175px; opacity: .98; pointer-events: none;
        }
        .fk-hero-glass { fill: rgba(31,130,127,.07); stroke: #78aaa7; stroke-width: 1.5; }
        .fk-hero-mullion { stroke: #6c9d9a; stroke-width: 2; opacity: .8; }
        .fk-hero-flow { fill: none; stroke: #23958c; stroke-width: 2.4;
            stroke-linecap: round; stroke-dasharray: 5 9; animation: fk-flow 2.4s linear infinite; }
        .fk-hero-dot { fill: #25a79b; animation: fk-pulse 2s ease-in-out infinite; }
        .fk-diagram-card {
            overflow: hidden; border: 1px solid #e0e9ef; border-radius: 16px;
            background: linear-gradient(135deg,#fff 0%,#fbfdfd 65%,#eff7f6 100%);
            box-shadow: 0 7px 22px rgba(27,48,68,.045); padding: 17px 18px 14px;
            margin: 16px 0 20px;
        }
        .fk-diagram-head { display:flex; align-items:flex-start; justify-content:space-between;
            gap:14px; margin-bottom:8px; }
        .fk-diagram-title { color:#203345; font-weight:750; font-size:13px; letter-spacing:-.01em; }
        .fk-diagram-subtitle { color:#718092; font-size:10px; margin-top:4px; line-height:1.45; }
        .fk-diagram-tag { flex:0 0 auto; border:1px solid #d8e9e6; color:#22766e;
            background:#eff8f6; padding:5px 8px; border-radius:99px;
            font-size:9px; font-weight:750; letter-spacing:.06em; }
        .fk-diagram-svg { display:block; width:100%; height:auto; max-height:260px; }
        .fk-diagram-note { color:#83909e; font-size:9px; margin-top:4px; }
        .fk-svg-label { font: 10px Inter, sans-serif; fill:#607385; }
        .fk-svg-small { font: 8px Inter, sans-serif; fill:#8796a4; }
        .fk-svg-strong { font: 11px Inter, sans-serif; fill:#2c4d5c; font-weight:700; }
        .fk-svg-load { stroke:#27958c; stroke-width:2.3; stroke-linecap:round;
            stroke-dasharray:7 7; animation: fk-flow 1.8s linear infinite; }
        .fk-svg-deflection { fill:none; stroke:#e19c43; stroke-width:3;
            stroke-linecap:round; stroke-dasharray:8 6;
            animation: fk-draw 2.2s ease-in-out infinite alternate; }
        .fk-svg-metal { fill:url(#fk-metal-grad); stroke:#478b89; stroke-width:2.5; }
        .fk-svg-inner { fill:#fbfdfd; stroke:#478b89; stroke-width:1.5; }
        .fk-svg-highlight { fill:none; stroke:#55aaa0; stroke-width:4;
            stroke-dasharray:12 8; animation: fk-flow 2.2s linear infinite; }
        .fk-profile-glow { animation: fk-glow 2.8s ease-in-out infinite; }
        .fk-diagram-mesh { stroke:#bfd4d6; stroke-width:1; opacity:.6; }
        .fk-support { fill:#edf3f6; stroke:#6f8595; stroke-width:1.5; }
        .fk-dimension { fill:none; stroke:#8295a3; stroke-width:1; }
        @keyframes fk-flow { to { stroke-dashoffset:-48; } }
        @keyframes fk-pulse { 0%,100% { opacity:.45; } 50% { opacity:1; } }
        @keyframes fk-glow { 0%,100% { filter:drop-shadow(0 0 1px rgba(40,140,130,.1)); }
            50% { filter:drop-shadow(0 0 7px rgba(40,140,130,.5)); } }
        @keyframes fk-draw { from { stroke-dashoffset:32; } to { stroke-dashoffset:0; } }
        @media (max-width: 800px) {
            .fk-heading-row { padding-right: 0; }
            .fk-hero-art { opacity:.18; right:-8%; top:20px; }
            .fk-diagram-card { padding:13px 12px 10px; }
            .fk-diagram-tag { display:none; }
        }
        @media (prefers-reduced-motion: reduce) {
            .fk-hero-flow, .fk-hero-dot, .fk-svg-load, .fk-svg-deflection,
            .fk-svg-highlight, .fk-profile-glow { animation:none !important; }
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
            <svg class="fk-hero-art" viewBox="0 0 300 190" role="img"
                 aria-label="Illustrative curtain wall facade with animated wind flow">
                <defs>
                    <linearGradient id="fk-hero-pane" x1="0" y1="0" x2="1" y2="1">
                        <stop offset="0" stop-color="#e8f3f4"/>
                        <stop offset="1" stop-color="#d5e8e9"/>
                    </linearGradient>
                </defs>
                <path d="M88 35 L246 18 L246 166 L88 183 Z"
                      fill="url(#fk-hero-pane)" stroke="#6e9f9e" stroke-width="2"/>
                <path class="fk-hero-mullion"
                      d="M140 29 V177 M193 23 V172 M88 84 L246 67 M88 134 L246 117"/>
                <path class="fk-hero-flow"
                      d="M9 61 C35 49 52 52 80 62
                         M5 95 C34 83 54 88 80 99
                         M12 132 C38 121 55 123 81 135"/>
                <path class="fk-hero-flow"
                      d="M255 47 C275 39 286 41 296 46
                         M255 147 C275 139 287 142 296 148"/>
                <circle class="fk-hero-dot" cx="77" cy="62" r="3.5"/>
                <circle class="fk-hero-dot" cx="78" cy="99" r="3.5" style="animation-delay:.5s"/>
                <circle class="fk-hero-dot" cx="78" cy="135" r="3.5" style="animation-delay:1s"/>
                <path d="M88 183 L246 166" stroke="#4c8182" stroke-width="4" opacity=".22"/>
            </svg>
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



def _diagram_card(title: str, subtitle: str, svg: str, tag: str = "ENGINEERING SCHEMATIC") -> None:
    """Render a labelled SVG diagram inside a responsive visual card."""
    st.markdown(
        f"""
        <div class="fk-diagram-card">
            <div class="fk-diagram-head">
                <div>
                    <div class="fk-diagram-title">{escape(title)}</div>
                    <div class="fk-diagram-subtitle">{escape(subtitle)}</div>
                </div>
                <div class="fk-diagram-tag">{escape(tag)}</div>
            </div>
            {svg}
            <div class="fk-diagram-note">
                Illustrative diagram only — not to scale and not a substitute for
                the numerical calculation.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_wind_facade_visual(net_pressure_pa: float) -> None:
    """Show a facade elevation with animated directional wind-flow cues."""
    direction = "INWARD PRESSURE" if net_pressure_pa >= 0 else "OUTWARD SUCTION"
    if net_pressure_pa >= 0:
        arrows = "".join(
            f'<path class="fk-svg-load" d="M{30+i*4} {y} H292" marker-end="url(#fk-wind-arrow)"/>'
            for i, y in enumerate((65, 105, 145))
        )
    else:
        arrows = "".join(
            f'<path class="fk-svg-load" d="M292 {y} H30" marker-end="url(#fk-wind-arrow)"/>'
            for y in (65, 105, 145)
        )
    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 720 210" role="img"
         aria-label="Facade elevation with {direction.lower()} arrows">
      <defs>
        <linearGradient id="fk-wind-glass" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#e7f2f3"/><stop offset="1" stop-color="#cfe3e5"/>
        </linearGradient>
        <marker id="fk-wind-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3"
                orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#27958c"
                stroke-width="1.3"/></marker>
      </defs>
      <rect x="330" y="24" width="300" height="158" rx="5" fill="url(#fk-wind-glass)"
            stroke="#6a999b" stroke-width="2"/>
      <path d="M405 24 V182 M480 24 V182 M555 24 V182 M330 77 H630 M330 129 H630"
            class="fk-diagram-mesh" stroke="#6a999b" stroke-width="2"/>
      <path d="M330 24 H630 V182 H330 Z" fill="none" stroke="#6a999b" stroke-width="3"/>
      {arrows}
      <path d="M46 28 L46 18 H276" stroke="#b8c8d0" stroke-width="1.2" fill="none"/>
      <text x="50" y="14" class="fk-svg-strong">{direction}</text>
      <text x="50" y="187" class="fk-svg-label">Net pressure: {net_pressure_pa:,.1f} Pa</text>
      <text x="480" y="202" text-anchor="middle" class="fk-svg-small">GLAZING + MULLION GRID</text>
    </svg>
    """
    _diagram_card(
        "Facade wind-action illustration",
        "Animated arrows indicate the sign of the calculated net facade pressure.",
        svg,
        direction,
    )


def render_section_visual(
    shape: str,
    width_mm: float,
    height_mm: float,
    thickness_mm: float,
    label: str = "SECTION IDEALISATION",
) -> None:
    """Draw a dimensioned rectangle or RHS cross-section from entered dimensions."""
    width = max(float(width_mm), 0.1)
    height = max(float(height_mm), 0.1)
    thickness = max(float(thickness_mm), 0.0)
    scale = min(240.0 / width, 142.0 / height)
    outer_w = width * scale
    outer_h = height * scale
    x = 345.0 - outer_w / 2.0
    y = 91.0 - outer_h / 2.0
    wall = max(4.0, min(18.0, thickness * scale))
    hollow = "RHS" in shape or "hollow" in shape.lower()
    outer = (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{outer_w:.1f}" height="{outer_h:.1f}" '
        'rx="5" class="fk-svg-metal fk-profile-glow"/>'
    )
    inner = ""
    if hollow and outer_w > 2 * wall and outer_h > 2 * wall:
        inner = (
            f'<rect x="{x+wall:.1f}" y="{y+wall:.1f}" '
            f'width="{outer_w-2*wall:.1f}" height="{outer_h-2*wall:.1f}" '
            'rx="2" class="fk-svg-inner"/>'
        )
    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 720 205" role="img"
         aria-label="{escape(shape)} cross-section with dimension labels">
      <defs>
        <linearGradient id="fk-metal-grad" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#cfe4e4"/><stop offset=".55" stop-color="#8db9b5"/>
          <stop offset="1" stop-color="#6d9f9d"/>
        </linearGradient>
        <marker id="fk-dim-arrow" markerWidth="6" markerHeight="6" refX="3" refY="3"
                orient="auto-start-reverse"><path d="M0 0 L6 3 L0 6" fill="#7e929f"/></marker>
      </defs>
      {outer}{inner}
      <path class="fk-svg-highlight" d="M{x+3:.1f} {y+outer_h/2:.1f} H{x+outer_w-3:.1f}"/>
      <path d="M{x:.1f} {y-22:.1f} V{y-10:.1f} M{x+outer_w:.1f} {y-22:.1f} V{y-10:.1f}
               M{x:.1f} {y-17:.1f} H{x+outer_w:.1f}" class="fk-dimension"
            marker-start="url(#fk-dim-arrow)" marker-end="url(#fk-dim-arrow)"/>
      <text x="345" y="{y-25:.1f}" text-anchor="middle" class="fk-svg-strong">
        Width {width:g} mm
      </text>
      <path d="M{x+outer_w+22:.1f} {y:.1f} H{x+outer_w+10:.1f}
               M{x+outer_w+22:.1f} {y+outer_h:.1f} H{x+outer_w+10:.1f}
               M{x+outer_w+17:.1f} {y:.1f} V{y+outer_h:.1f}" class="fk-dimension"
            marker-start="url(#fk-dim-arrow)" marker-end="url(#fk-dim-arrow)"/>
      <text x="{x+outer_w+27:.1f}" y="96" class="fk-svg-label">H {height:g} mm</text>
      <path d="M{x+wall/2:.1f} {y+outer_h/2:.1f} L490 152" class="fk-dimension"/>
      <text x="500" y="150" class="fk-svg-strong">t = {thickness:g} mm</text>
      <text x="500" y="166" class="fk-svg-small">Entered wall / specimen thickness</text>
      <text x="345" y="190" text-anchor="middle" class="fk-svg-small">{escape(label)}</text>
    </svg>
    """
    _diagram_card(
        "Extrusion cross-section",
        "A simplified section view linked to the dimensions entered on this page.",
        svg,
        "DIMENSIONED SCHEMATIC",
    )


def render_beam_visual(
    span_m: float,
    model: str,
    max_deflection_mm: float,
    udl_kn_m: float = 0.0,
    point_load_kn: float = 0.0,
) -> None:
    """Draw a schematic beam with animated loads and an exaggerated deflection line."""
    x0, x1 = 120.0, 620.0
    beam_y = 105.0
    amplitude = min(34.0, max(5.0, abs(max_deflection_mm) * 2.0))
    is_cantilever = "cantilever" in model.lower()
    fixed = (
        '<path d="M92 55 V155 M82 60 L92 68 M82 76 L92 84 M82 92 L92 100 '
        'M82 108 L92 116 M82 124 L92 132 M82 140 L92 148" '
        'stroke="#6f8595" stroke-width="2" fill="none"/>'
        if is_cantilever else ""
    )
    supports = "" if is_cantilever else (
        f'<path d="M{x0} {beam_y+2:.1f} l-16 26 h32 z M{x1} {beam_y+2:.1f} '
        f'l-16 26 h32 z" class="fk-support"/>'
    )
    udl = "".join(
        f'<path class="fk-svg-load" d="M{x0+i*48:.1f} 36 V{beam_y-8:.1f}" '
        'marker-end="url(#fk-beam-arrow)"/>'
        for i in range(11)
    ) if udl_kn_m > 0 else ""
    point_x = x0 + (x1-x0) * 0.52
    point = (
        f'<path class="fk-svg-load" d="M{point_x:.1f} 24 V{beam_y-8:.1f}" '
        'marker-end="url(#fk-beam-arrow)"/>'
        if point_load_kn > 0 else ""
    )
    deflection_path = (
        f"M{x0} {beam_y} Q{(x0+x1)/2:.1f} {beam_y+amplitude*1.9:.1f} {x1} {beam_y}"
    )
    if is_cantilever:
        deflection_path = (
            f"M{x0} {beam_y} Q{x0+180} {beam_y+amplitude*.8:.1f} "
            f"{x1} {beam_y+amplitude:.1f}"
        )
    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 720 210" role="img"
         aria-label="{escape(model)} beam load and deflection schematic">
      <defs>
        <marker id="fk-beam-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3"
                orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#27958c"
                stroke-width="1.3"/></marker>
      </defs>
      {fixed}{supports}
      <path d="M{x0} {beam_y} H{x1}" stroke="#36596b" stroke-width="7" stroke-linecap="round"/>
      {udl}{point}
      <path d="{deflection_path}" class="fk-svg-deflection"/>
      <text x="360" y="18" text-anchor="middle" class="fk-svg-strong">LOAD APPLICATION</text>
      <text x="360" y="174" text-anchor="middle" class="fk-svg-label">
        Deflection shown schematically · calculated maximum: {max_deflection_mm:.3f} mm
      </text>
      <text x="360" y="191" text-anchor="middle" class="fk-svg-small">
        Span = {span_m:g} m · {escape(model)}
      </text>
    </svg>
    """
    _diagram_card(
        "Mullion structural response",
        "Loads are animated; the deflected profile is exaggerated for visibility.",
        svg,
        "LOAD + DEFLECTION",
    )


def render_continuous_beam_visual(span_count: int, max_deflection_mm: float) -> None:
    """Draw a multi-span beam with continuous supports and a deflected shape cue."""
    count = max(2, min(int(span_count), 5))
    x0, x1, y = 60.0, 660.0, 99.0
    step = (x1 - x0) / count
    supports = "".join(
        f'<path d="M{x0+i*step:.1f} {y+3:.1f} l-12 22 h24 z" class="fk-support"/>'
        for i in range(count + 1)
    )
    loads = "".join(
        f'<path class="fk-svg-load" d="M{x0+18+i*step*.55:.1f} 27 V{y-8:.1f}" '
        'marker-end="url(#fk-cont-arrow)"/>'
        for i in range(count * 2)
    )
    curves = []
    for i in range(count):
        xa, xb = x0 + i * step, x0 + (i + 1) * step
        mid = (xa + xb) / 2
        curves.append(
            f"M{xa:.1f} {y:.1f} Q{mid:.1f} {y+22:.1f} {xb:.1f} {y:.1f}"
        )
    path = " ".join(curves)
    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 720 190" role="img"
         aria-label="{count}-span continuous beam schematic">
      <defs>
        <marker id="fk-cont-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3"
                orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#27958c"
                stroke-width="1.3"/></marker>
      </defs>
      {supports}
      <path d="M{x0} {y} H{x1}" stroke="#36596b" stroke-width="7" stroke-linecap="round"/>
      {loads}
      <path d="{path}" class="fk-svg-deflection"/>
      <text x="360" y="15" text-anchor="middle" class="fk-svg-strong">
        {count}-SPAN CONTINUOUS MEMBER
      </text>
      <text x="360" y="160" text-anchor="middle" class="fk-svg-label">
        Maximum calculated deflection: {max_deflection_mm:.3f} mm
      </text>
      <text x="360" y="178" text-anchor="middle" class="fk-svg-small">
        Diagram is illustrative; refer to span-by-span numerical results.
      </text>
    </svg>
    """
    _diagram_card(
        "Continuous mullion load path",
        "Animated load arrows and support points illustrate the continuous member arrangement.",
        svg,
        "MULTI-SPAN SYSTEM",
    )


def render_extrusion_process_visual(alloy: str, temper: str, thickness_mm: float) -> None:
    """Show a conceptual aluminium extrusion illustration alongside selected grade."""
    svg = f"""
    <svg class="fk-diagram-svg" viewBox="0 0 720 210" role="img"
         aria-label="Illustrative aluminium extrusion process">
      <defs>
        <linearGradient id="fk-extrude-metal" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0" stop-color="#e2eeee"/><stop offset=".55" stop-color="#91b8b5"/>
          <stop offset="1" stop-color="#679794"/>
        </linearGradient>
        <marker id="fk-extrude-arrow" markerWidth="7" markerHeight="7" refX="5" refY="3"
                orient="auto"><path d="M0 0 L6 3 L0 6" fill="none" stroke="#26958c"
                stroke-width="1.3"/></marker>
      </defs>
      <rect x="46" y="43" width="125" height="106" rx="10" fill="#e4ebf0" stroke="#9aabb7"/>
      <rect x="58" y="58" width="101" height="76" rx="5" fill="#c4d3dc" stroke="#8198a7"/>
      <path d="M88 75 H130 V117 H88 Z" fill="#f8fbfc" stroke="#577e88" stroke-width="4"/>
      <path d="M171 96 H230" stroke="#26958c" stroke-width="3" marker-end="url(#fk-extrude-arrow)"/>
      <path d="M230 70 H610 V122 H230 Z" fill="url(#fk-extrude-metal)"
            stroke="#548d8b" stroke-width="2"/>
      <path d="M230 86 H610 M230 106 H610" stroke="#eaf4f3" stroke-width="2" opacity=".8"/>
      <path class="fk-svg-highlight" d="M240 96 H600"/>
      <path d="M610 70 L660 82 V110 L610 122 Z" fill="#d4e5e5" stroke="#548d8b" stroke-width="2"/>
      <path d="M624 81 L647 87 V105 L624 111 Z" fill="#f7fbfb" stroke="#548d8b" stroke-width="2"/>
      <text x="108" y="166" text-anchor="middle" class="fk-svg-small">DIE / PROFILE FORM</text>
      <text x="420" y="58" text-anchor="middle" class="fk-svg-strong">
        EXTRUDED ALUMINIUM PROFILE
      </text>
      <text x="420" y="151" text-anchor="middle" class="fk-svg-label">
        {escape(alloy)} · {escape(temper)} · entered thickness {thickness_mm:g} mm
      </text>
      <text x="645" y="143" text-anchor="middle" class="fk-svg-small">SECTION</text>
    </svg>
    """
    _diagram_card(
        "Aluminium extrusion — process illustration",
        "A conceptual manufacturing visual to give the material-property lookup context.",
        svg,
        "MATERIAL OVERVIEW",
    )
