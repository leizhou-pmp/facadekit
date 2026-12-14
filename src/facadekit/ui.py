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


        /* Cinematic engineering workspace layer */
        .fk-page-header {
            min-height: 238px;
            padding: 34px 38px 32px;
            border: 1px solid rgba(91,190,180,.22);
            background:
                radial-gradient(ellipse at 78% 8%, rgba(48,196,177,.23), transparent 34%),
                radial-gradient(ellipse at 12% 105%, rgba(44,111,151,.22), transparent 42%),
                linear-gradient(112deg, #0b1b2d 0%, #102b40 48%, #0e4d51 100%);
            box-shadow: 0 18px 42px rgba(7,26,43,.17);
        }
        .fk-page-header:before {
            content: "";
            position: absolute;
            inset: 0;
            opacity: .25;
            pointer-events: none;
            background-image:
                linear-gradient(rgba(160,224,220,.10) 1px, transparent 1px),
                linear-gradient(90deg, rgba(160,224,220,.10) 1px, transparent 1px);
            background-size: 36px 36px;
            mask-image: linear-gradient(90deg, black, transparent 85%);
        }
        .fk-page-header:after {
            width: 380px;
            height: 380px;
            right: 4%;
            top: -230px;
            background: rgba(49,211,184,.14);
            filter: blur(10px);
        }
        .fk-heading-row {
            align-items: center;
            padding-right: 390px;
            min-height: 150px;
        }
        .fk-eyebrow {
            color: #78ddd0;
            position: relative;
            z-index: 2;
        }
        .fk-eyebrow-dot {
            background: #5de2cb;
            box-shadow: 0 0 0 4px rgba(93,226,203,.14), 0 0 16px rgba(93,226,203,.8);
            animation: fk-pulse 2s ease-in-out infinite;
        }
        .fk-page-title {
            color: #f5fbff;
            font-size: clamp(29px, 3.3vw, 43px);
            text-shadow: 0 4px 24px rgba(2,13,24,.22);
        }
        .fk-page-subtitle {
            color: #bdd0dc;
            font-size: 14px;
            max-width: 690px;
        }
        .fk-status-pill {
            border-color: rgba(143,229,215,.34);
            background: rgba(231,255,249,.10);
            color: #a1eee0;
            backdrop-filter: blur(10px);
        }
        .fk-hero-art {
            width: 405px;
            height: 230px;
            right: 2.2%;
            top: 4px;
            filter: drop-shadow(0 14px 24px rgba(0,0,0,.22));
        }
        .fk-hero-mullion { stroke: #a5e9df; stroke-width: 1.7; opacity:.9; }
        .fk-hero-flow { stroke: #66efd0; filter: drop-shadow(0 0 4px rgba(86,238,207,.7)); }
        .fk-hero-dot { fill: #c2fff1; filter: drop-shadow(0 0 5px #52ebd0); }
        .fk-report-card {
            position: relative;
            overflow: hidden;
            border: 1px solid rgba(140,202,198,.28);
            border-radius: 22px;
            padding: 21px;
            min-height: 430px;
            background:
                radial-gradient(circle at 90% 2%, rgba(64,185,168,.22), transparent 36%),
                linear-gradient(145deg, #0d2335, #10394a 68%, #11585a);
            box-shadow: 0 18px 42px rgba(13,48,63,.18);
            color: #f3fbff;
        }
        .fk-report-topline {
            display:flex; justify-content:space-between; align-items:center; gap:10px;
            color:#85dcd0; font-size:9px; font-weight:800; letter-spacing:.14em;
        }
        .fk-live-dot {
            display:inline-block; width:7px; height:7px; border-radius:50%;
            background:#55edc7; margin-right:7px; box-shadow:0 0 12px #55edc7;
            animation:fk-pulse 1.4s ease-in-out infinite;
        }
        .fk-report-title {
            font-size:19px; line-height:1.22; font-weight:800; letter-spacing:-.04em;
            color:#f5fcff; margin:16px 0 5px;
        }
        .fk-report-meta { color:#a8c2cd; font-size:10px; margin-bottom:16px; }
        .fk-report-paper {
            width:88%; margin:0 auto; padding:16px 17px 14px; border-radius:9px;
            background:linear-gradient(145deg,#fff,#eef5f7);
            color:#193148; box-shadow:0 15px 35px rgba(0,0,0,.25);
            transform:rotate(-1.1deg); animation:fk-paper-float 5s ease-in-out infinite;
        }
        .fk-paper-brand { font-size:7px; font-weight:900; letter-spacing:.17em; color:#197c77; }
        .fk-paper-heading { font-size:12px; font-weight:800; margin:11px 0 3px; color:#20374b; }
        .fk-paper-copy { font-size:7px; color:#778b99; margin-bottom:9px; }
        .fk-paper-rule { height:1px; background:#d8e4e9; margin:8px 0; }
        .fk-paper-chart { display:flex; gap:5px; align-items:flex-end; height:48px;
            padding:5px 7px; border-radius:5px; background:#f2f7f8; }
        .fk-paper-bar { flex:1; border-radius:3px 3px 0 0;
            background:linear-gradient(180deg,#31b49f,#347d98);
            animation:fk-bars 2.5s ease-in-out infinite alternate; }
        .fk-paper-bar:nth-child(2) { animation-delay:.25s; }
        .fk-paper-bar:nth-child(3) { animation-delay:.5s; }
        .fk-paper-bar:nth-child(4) { animation-delay:.75s; }
        .fk-paper-bar:nth-child(5) { animation-delay:1s; }
        .fk-report-status {
            display:flex; justify-content:space-between; gap:10px; margin-top:16px;
            padding:10px 12px; border-radius:11px;
            border:1px solid rgba(154,222,213,.2); background:rgba(225,255,250,.07);
            font-size:9px; color:#c1d9df;
        }
        .fk-report-status strong { color:#8ef0d8; }
        .fk-workflow {
            display:grid; grid-template-columns:repeat(3,minmax(0,1fr));
            gap:12px; margin:6px 0 22px;
        }
        .fk-workflow-step {
            position:relative; display:flex; align-items:center; gap:11px;
            padding:13px 15px; border:1px solid #e1eaf0; border-radius:14px;
            background:rgba(255,255,255,.88); box-shadow:0 6px 17px rgba(21,44,65,.04);
        }
        .fk-workflow-num {
            display:flex; align-items:center; justify-content:center; flex:0 0 30px;
            width:30px; height:30px; border-radius:10px; color:#157b72;
            background:#e8f6f3; font-size:11px; font-weight:850;
        }
        .fk-workflow-label { font-size:11px; font-weight:750; color:#213648; }
        .fk-workflow-desc { font-size:9px; color:#78899a; margin-top:2px; }
        .fk-report-small-stat {
            border:1px solid rgba(166,218,211,.2);
            border-radius:12px; padding:12px; background:rgba(240,255,252,.06);
        }
        .fk-report-small-stat span { display:block; color:#9cbac5; font-size:9px; }
        .fk-report-small-stat strong {
            display:block; color:#f1fffb; font-size:16px; margin-top:4px;
        }
        @keyframes fk-paper-float {
            0%,100% { transform:translateY(0) rotate(-1.1deg); }
            50% { transform:translateY(-7px) rotate(.35deg); }
        }
        @keyframes fk-bars {
            from { opacity:.55; transform:scaleY(.78); transform-origin:bottom; }
            to { opacity:1; transform:scaleY(1); transform-origin:bottom; }
        }
        @media(max-width:800px) {
            .fk-page-header { min-height:220px; padding:24px 20px; }
            .fk-heading-row { padding-right:0; }
            .fk-hero-art { width:260px; height:165px; opacity:.28; right:-4%; top:42px; }
            .fk-workflow { grid-template-columns:1fr; }
            .fk-report-card { min-height:360px; }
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

        /* Dark engineering workbench theme */
        [data-testid="stAppViewContainer"] {
            background:
                radial-gradient(ellipse at 78% 0%, rgba(20,133,139,.13), transparent 31%),
                linear-gradient(135deg,#07121f 0%,#0a1725 53%,#0a1b2a 100%);
            color:#e4edf4;
        }
        [data-testid="stHeader"] {
            background:rgba(7,18,31,.88);
            backdrop-filter:blur(14px);
        }
        section[data-testid="stSidebar"] {
            background:linear-gradient(180deg,#071321 0%,#0b1b2a 100%);
            border-right:1px solid #1c3548;
        }
        [data-testid="stSidebarNav"] a { color:#a9c0ce; }
        [data-testid="stSidebarNav"] a:hover {
            background:rgba(51,195,177,.12);
            color:#e5fffa;
        }
        [data-testid="stSidebarNav"] a[aria-current="page"] {
            background:linear-gradient(90deg,rgba(40,183,167,.23),rgba(40,183,167,.08));
            color:#8cebdc;
            border-left:2px solid #3bd7c3;
        }
        .fk-sidebar-brand { border-bottom-color:#1e3a4d; }
        .fk-brand-name { color:#edf6fb; }
        .fk-brand-caption { color:#839cac; }
        .fk-page-header {
            border-color:rgba(81,194,182,.24);
            box-shadow:0 18px 42px rgba(0,0,0,.24);
        }
        .fk-section-title { color:#ecf5fa; }
        .fk-section-caption { color:#9db1bf; }
        .fk-section-kicker { color:#5dd7c5; }
        h1,h2,h3 { color:#eaf4f8; }
        p,label,.stMarkdown { color:#dce8ef; }
        .stCaption,[data-testid="stCaptionContainer"] { color:#91a7b6; }
        [data-testid="stMetric"] {
            border:1px solid #203b4f;
            background:linear-gradient(145deg,rgba(18,39,56,.97),rgba(12,29,44,.97));
            box-shadow:0 10px 24px rgba(0,0,0,.14);
        }
        [data-testid="stMetricLabel"] { color:#9eb5c3; }
        [data-testid="stMetricValue"] { color:#f1fbff; }
        div[data-baseweb="input"] > div,
        div[data-baseweb="select"] > div,
        div[data-baseweb="textarea"] > div {
            border-color:#29475b;
            background:#102638;
            color:#edf7fb;
        }
        div[data-baseweb="input"] input,
        div[data-baseweb="textarea"] textarea {
            color:#edf7fb !important;
            caret-color:#63e1d0;
        }
        div[data-baseweb="select"] div,
        div[data-baseweb="select"] input { color:#edf7fb !important; }
        [data-testid="stNumberInput"] label,
        [data-testid="stTextInput"] label,
        [data-testid="stSelectbox"] label,
        [data-testid="stCheckbox"] label,
        [data-testid="stTextArea"] label {
            color:#adc1ce;
        }
        [data-baseweb="popover"] { background:#132b3d; color:#edf7fb; }
        [role="listbox"] { background:#132b3d; }
        [role="option"] { color:#e4eff5; }
        .stTabs [data-baseweb="tab-list"] { border-bottom-color:#1d394d; }
        .stTabs [data-baseweb="tab"] {
            background:rgba(17,39,56,.84);
            color:#9fb5c3;
            border:1px solid #1e3b4f;
        }
        .stTabs [aria-selected="true"] {
            background:linear-gradient(135deg,#123d4a,#145c5b) !important;
            color:#a3f5e6 !important;
            border-color:#287f7b;
        }
        [data-testid="stVerticalBlockBorderWrapper"] {
            border-color:#203e52;
            background:linear-gradient(145deg,rgba(17,37,54,.94),rgba(12,28,43,.94));
            box-shadow:0 10px 24px rgba(0,0,0,.14);
        }
        [data-testid="stAlert"] {
            background:rgba(34,53,69,.88);
            border-color:#345368;
            color:#dcebf1;
        }
        [data-testid="stAlert"] p { color:#dcebf1; }
        .stButton > button,.stDownloadButton > button {
            background:#142c3e;
            color:#e7f3f7;
            border-color:#2b4a5e;
        }
        .stButton > button[kind="primary"] {
            background:linear-gradient(135deg,#19a996,#117c81);
            border-color:#36c8b3;
            color:#f4fffd;
            box-shadow:0 8px 20px rgba(22,161,149,.22);
        }
        [data-testid="stDataFrame"],[data-testid="stTable"] {
            border-color:#29465a;
            background:#102638;
        }
        [data-testid="stDataFrame"] * { color:#e2eef4; }
        .fk-diagram-card {
            border-color:#24475a;
            background:
                radial-gradient(ellipse at 92% 0%,rgba(32,143,141,.14),transparent 40%),
                linear-gradient(145deg,#102638,#0b1d2d 78%);
            box-shadow:0 14px 32px rgba(0,0,0,.20);
        }
        .fk-diagram-title { color:#e9f7fa; }
        .fk-diagram-subtitle,.fk-diagram-note { color:#90a9b8; }
        .fk-diagram-tag {
            color:#8eeadd;
            background:rgba(35,160,146,.12);
            border-color:rgba(69,204,187,.25);
        }
        .fk-svg-label { fill:#b6cad5; }
        .fk-svg-small { fill:#829cac; }
        .fk-svg-strong { fill:#d4eef0; }
        .fk-support { fill:#172f41; stroke:#91adbd; }
        .fk-dimension { stroke:#8aa3b2; }
        .fk-svg-inner { fill:#102638; stroke:#69aca7; }
        .fk-report-card {
            box-shadow:0 20px 42px rgba(0,0,0,.24);
        }
        .fk-report-paper {
            box-shadow:0 18px 38px rgba(0,0,0,.38);
        }
        .fk-workflow-step {
            background:linear-gradient(145deg,#112a3c,#0d2031);
            border-color:#244256;
            box-shadow:0 8px 22px rgba(0,0,0,.13);
        }
        .fk-workflow-label { color:#e2f0f5; }
        .fk-workflow-desc { color:#91a9b8; }
        .fk-report-small-stat {
            background:linear-gradient(145deg,#112b3d,#102437);
            border-color:#26475b;
        }
        .fk-report-small-stat span { color:#91acbc; }
        .fk-report-small-stat strong { color:#eef9fc; }
        hr { border-color:#203e52; }
        a { color:#66dccc; }
        @media(max-width:800px) {
            .block-container { padding:1rem .75rem 2.4rem; }
            .fk-page-header { padding:22px 18px; }
        }

        /* Final layout corrections: stable margins, no overlapping badge, complete diagrams */
        [data-testid="stMainBlockContainer"], .stMainBlockContainer, .block-container {
            box-sizing:border-box !important;
            width:100% !important;
            max-width:1680px !important;
            margin-left:auto !important;
            margin-right:auto !important;
            padding-left:clamp(22px,3vw,52px) !important;
            padding-right:clamp(22px,3vw,52px) !important;
            padding-top:2rem !important;
            padding-bottom:3rem !important;
        }
        .fk-page-header {
            min-height:220px;
            padding:30px 34px;
            border-radius:18px;
            margin-bottom:24px;
        }
        .fk-heading-row {
            display:flex;
            position:relative;
            z-index:2;
            padding-right:0 !important;
            width:100%;
            min-height:145px;
            align-items:center;
        }
        .fk-heading-copy {
            width:58%;
            max-width:720px;
            position:relative;
            z-index:3;
        }
        .fk-page-title {
            font-size:clamp(32px,3.4vw,46px);
            margin-bottom:8px;
        }
        .fk-page-subtitle { max-width:650px; font-size:14px; }
        .fk-hero-capabilities {
            display:flex;
            align-items:center;
            flex-wrap:wrap;
            gap:10px;
            margin-top:18px;
            color:#85c9c4;
            font-size:9px;
            font-weight:800;
            letter-spacing:.10em;
        }
        .fk-hero-capabilities i {
            width:4px;height:4px;border-radius:50%;
            background:#49cbb8;box-shadow:0 0 8px rgba(73,203,184,.6);
        }
        .fk-status-pill { display:none !important; }
        .fk-hero-art {
            width:39%;
            max-width:440px;
            height:auto;
            right:2%;
            top:50%;
            transform:translateY(-50%);
            opacity:1;
        }
        .fk-section-visual-stage {
            min-height:230px;
            padding:14px 20px 8px;
            display:flex;
            flex-direction:column;
            align-items:center;
            justify-content:center;
            background:
                radial-gradient(ellipse at 50% 55%,rgba(62,163,154,.10),transparent 48%),
                linear-gradient(180deg,rgba(9,25,39,.2),rgba(15,39,54,.38));
            border:1px solid rgba(102,160,167,.16);
            border-radius:14px;
        }
        .fk-section-dimension {
            display:flex;
            align-items:center;
            justify-content:center;
            gap:9px;
            color:#a9c4d0;
            font-size:11px;
            letter-spacing:.04em;
        }
        .fk-section-dimension span {
            width:90px;height:1px;background:#577f90;
        }
        .fk-section-visual-row {
            display:flex;
            align-items:center;
            justify-content:center;
            gap:18px;
            width:100%;
            min-height:145px;
        }
        .fk-section-profile {
            position:relative;
            width:min(260px,40vw);
            height:130px;
            border:var(--fk-wall,8px) solid #75c4bc;
            border-radius:7px;
            background:linear-gradient(145deg,#b8e4dd,#4d9094 55%,#2c687c);
            box-shadow:0 0 0 1px rgba(180,249,239,.24),
                       0 10px 35px rgba(0,0,0,.25),
                       0 0 28px rgba(53,194,174,.14);
            animation:fk-section-breathe 4s ease-in-out infinite;
        }
        .fk-section-profile:not(.fk-section-hollow) {
            border:1px solid #a3e5d9;
            border-radius:5px;
        }
        .fk-section-hollow { background:#75c4bc; }
        .fk-section-void {
            position:absolute;
            inset:var(--fk-wall);
            border-radius:2px;
            background:linear-gradient(145deg,#0c2334,#102d40);
            box-shadow:inset 0 0 22px rgba(0,0,0,.28);
        }
        .fk-section-height-dim,.fk-section-thickness {
            display:flex;align-items:center;gap:7px;
            color:#a9c4d0;font-size:10px;white-space:nowrap;
        }
        .fk-section-height-dim span {
            height:104px;width:1px;background:#577f90;display:block;
        }
        .fk-section-thickness { flex-direction:column; }
        .fk-section-thickness i {
            width:34px;height:8px;border-radius:3px;
            background:#80c9bf;box-shadow:0 0 14px rgba(75,212,188,.32);
        }
        .fk-section-type-label {
            display:flex;align-items:center;gap:8px;
            color:#91b0bd;font-size:9px;font-weight:700;letter-spacing:.08em;
            text-transform:uppercase;margin-top:8px;
        }
        .fk-section-type-label .fk-live-dot {
            width:6px;height:6px;border-radius:50%;background:#5de2cb;
            box-shadow:0 0 10px #5de2cb;
        }
        @keyframes fk-section-breathe {
            0%,100% { box-shadow:0 0 0 1px rgba(180,249,239,.2),
                0 10px 35px rgba(0,0,0,.25),0 0 18px rgba(53,194,174,.10); }
            50% { box-shadow:0 0 0 1px rgba(180,249,239,.36),
                0 12px 38px rgba(0,0,0,.27),0 0 32px rgba(53,194,174,.25); }
        }
        @media(max-width:900px) {
            [data-testid="stMainBlockContainer"],.stMainBlockContainer,.block-container {
                padding-left:18px !important;padding-right:18px !important;
            }
            .fk-page-header { min-height:230px;padding:24px 22px; }
            .fk-heading-row { min-height:160px; }
            .fk-heading-copy { width:72%; }
            .fk-page-title { font-size:32px; }
            .fk-hero-art { width:38%;right:0;opacity:.52; }
        }
        @media(max-width:600px) {
            .fk-page-header { padding:21px 18px; }
            .fk-heading-copy { width:100%; }
            .fk-page-title { font-size:29px; }
            .fk-page-subtitle { max-width:100%;font-size:12px; }
            .fk-hero-art { width:55%;right:-8%;top:auto;bottom:-8px;transform:none;opacity:.19; }
            .fk-hero-capabilities { max-width:90%;font-size:8px; }
            .fk-section-profile { width:180px;height:100px; }
            .fk-section-visual-row { gap:9px; }
            .fk-section-height-dim,.fk-section-thickness { font-size:8px; }
            .fk-section-height-dim span { height:82px; }
        }

        @media(max-width:600px) {
            .stTabs [data-baseweb="tab-list"] {
                display:flex !important;
                flex-wrap:wrap !important;
                overflow:visible !important;
                width:100% !important;
                height:auto !important;
                gap:6px !important;
            }
            .stTabs [data-baseweb="tab"] {
                flex:1 1 calc(50% - 6px) !important;
                min-width:0 !important;
                max-width:none !important;
                height:auto !important;
                min-height:40px;
                padding:8px 6px !important;
                white-space:normal !important;
                text-align:center !important;
                justify-content:center !important;
                line-height:1.25 !important;
            }
        }

        /* Wrap-safe radio navigation used by the main calculator workspace */
        [data-testid="stRadio"] { margin:0 0 13px; }
        [data-testid="stRadio"] div[role="radiogroup"] {
            display:flex !important;
            flex-direction:row !important;
            flex-wrap:wrap !important;
            align-items:stretch !important;
            gap:8px !important;
            width:100% !important;
        }
        [data-testid="stRadio"] div[role="radiogroup"] label {
            display:flex !important;
            flex:0 0 auto !important;
            align-items:center !important;
            justify-content:center !important;
            min-height:42px;
            margin:0 !important;
            padding:8px 15px !important;
            border:1px solid #29485b;
            border-radius:10px;
            background:linear-gradient(145deg,#102638,#0d2030);
            color:#a9c0ce !important;
            transition:background .16s ease,border-color .16s ease,transform .16s ease;
        }
        [data-testid="stRadio"] div[role="radiogroup"] label:has(input:checked) {
            border-color:#35bdaa;
            background:linear-gradient(135deg,#15545b,#123a4b);
            color:#d8fff7 !important;
            box-shadow:0 5px 18px rgba(26,176,158,.12);
        }
        [data-testid="stRadio"] div[role="radiogroup"] label:hover {
            border-color:#4f918f;
            transform:translateY(-1px);
        }
        @media(max-width:600px) {
            [data-testid="stRadio"] div[role="radiogroup"] label {
                flex:1 1 calc(50% - 8px) !important;
                min-width:0 !important;
                max-width:calc(50% - 4px) !important;
                padding:8px 7px !important;
                white-space:normal !important;
                text-align:center;
            }
            [data-testid="stRadio"] div[role="radiogroup"] label p {
                font-size:11px !important;
                line-height:1.25 !important;
                text-align:center !important;
                margin:0 !important;
            }
        }
        .fk-engineering-notice {
            display:flex;align-items:center;gap:11px;
            padding:11px 15px;margin:0 0 17px;
            border:1px solid rgba(207,168,91,.25);
            border-radius:11px;
            background:linear-gradient(100deg,rgba(91,69,34,.32),rgba(64,51,33,.22));
            color:#c8d2d5;font-size:11px;line-height:1.55;
        }
        .fk-notice-mark {
            display:flex;align-items:center;justify-content:center;
            width:19px;height:19px;flex:0 0 19px;border-radius:50%;
            border:1px solid rgba(235,196,126,.6);color:#f0c77c;
            font-size:11px;font-weight:800;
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
    """Render a balanced facade banner without a floating status badge."""
    st.markdown(
        f"""
        <div class="fk-page-header">
            <div class="fk-eyebrow"><span class="fk-eyebrow-dot"></span>{escape(section)}</div>
            <div class="fk-heading-row">
                <div class="fk-heading-copy">
                    <h1 class="fk-page-title">{escape(title)}</h1>
                    <p class="fk-page-subtitle">{escape(subtitle)}</p>
                    <div class="fk-hero-capabilities">
                        <span>WIND ACTIONS</span><i></i><span>MEMBER ANALYSIS</span>
                        <i></i><span>SECTION PROPERTIES</span>
                    </div>
                </div>
            </div>
            <svg class="fk-hero-art" viewBox="0 0 420 230" role="img"
                 aria-label="Architectural curtain wall with animated airflow">
                <defs>
                    <linearGradient id="fk-hero-pane" x1="0" y1="0" x2="1" y2="1">
                        <stop offset="0" stop-color="#d7f5ef" stop-opacity=".95"/>
                        <stop offset=".55" stop-color="#8fc9c9" stop-opacity=".65"/>
                        <stop offset="1" stop-color="#2e737f" stop-opacity=".55"/>
                    </linearGradient>
                    <linearGradient id="fk-hero-edge" x1="0" y1="0" x2="0" y2="1">
                        <stop offset="0" stop-color="#9af4df"/>
                        <stop offset="1" stop-color="#3d9caa"/>
                    </linearGradient>
                </defs>
                <path d="M132 26 L365 7 L365 190 L132 212 Z"
                      fill="url(#fk-hero-pane)" stroke="url(#fk-hero-edge)" stroke-width="2.4"/>
                <path class="fk-hero-mullion"
                      d="M190 21 V207 M248 16 V201 M306 11 V196
                         M132 72 L365 54 M132 119 L365 100 M132 165 L365 146"/>
                <path class="fk-hero-flow"
                      d="M8 46 C44 23 79 31 118 52
                         M4 87 C43 64 81 73 119 94
                         M10 130 C47 108 80 117 119 139
                         M12 174 C49 152 82 159 120 181"/>
                <path class="fk-hero-flow"
                      d="M374 44 C394 31 405 35 417 41
                         M376 158 C395 145 406 148 418 155"/>
                <circle class="fk-hero-dot" cx="119" cy="52" r="4"/>
                <circle class="fk-hero-dot" cx="119" cy="94" r="4" style="animation-delay:.4s"/>
                <circle class="fk-hero-dot" cx="119" cy="139" r="4" style="animation-delay:.8s"/>
                <circle class="fk-hero-dot" cx="120" cy="181" r="4" style="animation-delay:1.2s"/>
                <path d="M132 212 L365 190" stroke="#a8fff0" stroke-width="5" opacity=".4"/>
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
    html = f"""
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
    """
    st.html(html)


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
    """Render a responsive CSS cross-section that is not dependent on SVG support."""
    width = max(float(width_mm), 0.1)
    height = max(float(height_mm), 0.1)
    thickness = max(float(thickness_mm), 0.0)
    hollow = "RHS" in shape or "hollow" in shape.lower()
    wall_px = max(7, min(24, 7 + thickness * 1.4))
    profile_class = "fk-section-profile fk-section-hollow" if hollow else "fk-section-profile"
    inner = '<div class="fk-section-void"></div>' if hollow else ""
    html = f"""
    <div class="fk-diagram-card">
        <div class="fk-diagram-head">
            <div>
                <div class="fk-diagram-title">Section geometry</div>
                <div class="fk-diagram-subtitle">
                    Cross-section visual is linked to the dimensions entered above.
                </div>
            </div>
            <div class="fk-diagram-tag">LIVE SECTION VIEW</div>
        </div>
        <div class="fk-section-visual-stage">
            <div class="fk-section-dimension fk-section-dim-top">
                <span></span><b>W {width:g} mm</b><span></span>
            </div>
            <div class="fk-section-visual-row">
                <div class="fk-section-height-dim">
                    <span></span><b>H {height:g} mm</b>
                </div>
                <div class="{profile_class}" style="--fk-wall:{wall_px}px">
                    {inner}
                </div>
                <div class="fk-section-thickness">
                    <i></i>
                    <b>t {thickness:g} mm</b>
                </div>
            </div>
            <div class="fk-section-type-label">
                <span class="fk-live-dot"></span>
                {escape(shape)} · {escape(label)}
            </div>
        </div>
        <div class="fk-diagram-note">
            Illustrative geometry only — confirm dimensions and section
            idealisation before design use.
        </div>
    </div>
    """
    st.html(html)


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



def render_report_preview(project: str, report_title: str, calculation_type: str) -> None:
    """Render a dark animated document preview for the report builder."""
    project_text = escape(project or "Untitled project")
    title_text = escape(report_title or "Engineering calculation")
    calc_text = escape(calculation_type or "Calculation report")
    st.markdown(
        f"""
        <div class="fk-report-card">
            <div class="fk-report-topline">
                <span><i class="fk-live-dot"></i>DOCUMENT PREVIEW</span>
                <span>PDF · A4</span>
            </div>
            <div class="fk-report-title">{title_text}</div>
            <div class="fk-report-meta">{project_text} &nbsp;·&nbsp; {calc_text}</div>
            <div class="fk-report-paper">
                <div class="fk-paper-brand">FACADEKIT / ENGINEERING</div>
                <div class="fk-paper-heading">{title_text}</div>
                <div class="fk-paper-copy">{project_text} · Calculation summary</div>
                <div class="fk-paper-rule"></div>
                <div style="font-size:8px;font-weight:800;color:#2c6470;">
                    01 &nbsp; DESIGN BASIS
                </div>
                <div style="height:4px;width:82%;background:#dce8eb;
                            border-radius:5px;margin-top:5px;"></div>
                <div style="height:4px;width:57%;background:#e5edef;
                            border-radius:5px;margin-top:4px;"></div>
                <div class="fk-paper-rule"></div>
                <div style="font-size:8px;font-weight:800;color:#2c6470;">
                    02 &nbsp; CALCULATION OUTPUT
                </div>
                <div class="fk-paper-chart">
                    <i class="fk-paper-bar" style="height:43%;"></i>
                    <i class="fk-paper-bar" style="height:72%;"></i>
                    <i class="fk-paper-bar" style="height:55%;"></i>
                    <i class="fk-paper-bar" style="height:91%;"></i>
                    <i class="fk-paper-bar" style="height:64%;"></i>
                </div>
                <div class="fk-paper-rule"></div>
                <div style="display:flex;justify-content:space-between;
                            font-size:7px;color:#718895;">
                    <span>INPUTS & ASSUMPTIONS</span><span>REVIEW COPY</span>
                </div>
            </div>
            <div class="fk-report-status">
                <span>Report assembly</span><strong>READY TO GENERATE</strong>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_report_workflow() -> None:
    """Render the report preparation stages."""
    st.markdown(
        """
        <div class="fk-workflow">
            <div class="fk-workflow-step">
                <div class="fk-workflow-num">01</div>
                <div><div class="fk-workflow-label">Project details</div>
                     <div class="fk-workflow-desc">Identify the calculation</div></div>
            </div>
            <div class="fk-workflow-step">
                <div class="fk-workflow-num">02</div>
                <div><div class="fk-workflow-label">Technical content</div>
                     <div class="fk-workflow-desc">Inputs, results and assumptions</div></div>
            </div>
            <div class="fk-workflow-step">
                <div class="fk-workflow-num">03</div>
                <div><div class="fk-workflow-label">Generate PDF</div>
                     <div class="fk-workflow-desc">Download a review record</div></div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )



def render_engineering_notice(message: str) -> None:
    """Render a compact engineering caution banner without a large alert block."""
    st.html(
        f"""
        <div class="fk-engineering-notice">
            <span class="fk-notice-mark">!</span>
            <span>{escape(message)}</span>
        </div>
        """
    )
