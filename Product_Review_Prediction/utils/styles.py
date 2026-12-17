"""Dark obsidian, crimson red, and forest green UI styling and components for ReviewIQ."""

import html
from typing import Dict, List


def clean_html(raw_html: str) -> str:
    """Strip leading whitespace and blank lines so Markdown never treats HTML as code blocks."""
    return "\n".join(line.strip() for line in raw_html.splitlines() if line.strip())


def get_custom_css() -> str:
    """Return custom CSS implementing ReviewIQ's dark black/red/green editorial theme."""
    return clean_html("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=IBM+Plex+Sans:wght@500;600;700&display=swap');

:root {
    --bg-black: #0B0D0E;
    --surface-1: #131619;
    --surface-2: #181C20;
    --border-subtle: #252B31;
    --border-strong: #323A42;
    --text-primary: #F2F4F5;
    --text-secondary: #9AA3AD;
    --green-deep: #14532D;
    --green-mid: #1F7A4C;
    --green-soft: #4ADE80;
    --red-deep: #7F1D1D;
    --red-mid: #B91C1C;
    --red-soft: #F87171;
    --shadow-dark: 0 12px 30px rgba(0, 0, 0, 0.42);
}

html, body, [class*="css"] {
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    color: var(--text-primary);
}

.stApp {
    background:
        radial-gradient(circle at 8% 8%, rgba(20, 83, 45, 0.16) 0%, transparent 38%),
        radial-gradient(circle at 92% 10%, rgba(127, 29, 29, 0.15) 0%, transparent 38%),
        linear-gradient(180deg, #0B0D0E 0%, #0F1214 100%);
    color: var(--text-primary);
}

[data-testid="stHeader"] {
    background: rgba(11, 13, 14, 0.78);
    backdrop-filter: blur(8px);
    border-bottom: 1px solid rgba(37, 43, 49, 0.6);
}

.block-container {
    padding-top: 2.1rem;
    padding-bottom: 3rem;
    max-width: 1180px;
}

h1, h2, h3, h4 {
    font-family: 'IBM Plex Sans', 'Inter', sans-serif !important;
    color: var(--text-primary) !important;
    letter-spacing: -0.02em;
}

p, li, span, label {
    color: var(--text-primary);
}

/* Sidebar Styling */
[data-testid="stSidebar"] {
    background: #0E1113;
    border-right: 1px solid var(--border-subtle);
}

[data-testid="stSidebar"] .stRadio > label {
    font-size: 0.72rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.08em !important;
    text-transform: uppercase !important;
    color: var(--text-secondary) !important;
    margin-bottom: 0.5rem !important;
}

[data-testid="stSidebar"] [role="radiogroup"] {
    gap: 0.35rem;
}

[data-testid="stSidebar"] [role="radiogroup"] label {
    background: #131619;
    border: 1px solid #22272D;
    border-radius: 10px;
    padding: 0.62rem 0.85rem;
    transition: background-color 0.18s ease, border-color 0.18s ease;
    cursor: pointer;
}

[data-testid="stSidebar"] [role="radiogroup"] label:hover {
    background: #181D21;
    border-color: #343D46;
}

[data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(90deg, rgba(20, 83, 45, 0.35) 0%, #161B1E 100%);
    border: 1px solid #1F7A4C;
    border-left: 3px solid #22995A;
    font-weight: 600;
}

/* Surface Cards */
.glass-card {
    background: var(--surface-1);
    border: 1px solid var(--border-subtle);
    box-shadow: var(--shadow-dark);
    border-radius: 14px;
    padding: 1.45rem;
    transition: border-color 0.2s ease, transform 0.2s ease;
}

.glass-card:hover {
    border-color: var(--border-strong);
    transform: translateY(-2px);
}

.hero-shell {
    background: linear-gradient(145deg, #13171A 0%, #101416 60%, #171214 100%);
    border: 1px solid var(--border-subtle);
    border-top: 2px solid #1F7A4C;
    box-shadow: var(--shadow-dark);
    border-radius: 16px;
    padding: 2.2rem 2.2rem;
    margin-bottom: 1.4rem;
}

.hero-pill {
    display: inline-flex;
    align-items: center;
    background: rgba(127, 29, 29, 0.25);
    border: 1px solid rgba(185, 28, 28, 0.55);
    color: #FCA5A5;
    padding: 0.28rem 0.78rem;
    border-radius: 6px;
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.02em;
    margin-bottom: 1rem;
}

.hero-title {
    font-family: 'IBM Plex Sans', 'Inter', sans-serif;
    font-size: 2.55rem;
    font-weight: 700;
    line-height: 1.15;
    color: #F2F4F5;
    margin: 0 0 0.85rem 0;
}

.hero-subtitle {
    font-size: 1.02rem;
    line-height: 1.62;
    color: #A7B0BA;
    margin: 0 0 1rem 0;
    max-width: 560px;
}

.page-header {
    background: linear-gradient(135deg, #13171A 0%, #111416 70%, #181214 100%);
    border: 1px solid var(--border-subtle);
    border-left: 3px solid #1F7A4C;
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.35);
    border-radius: 14px;
    padding: 1.35rem 1.65rem;
    margin-bottom: 1.35rem;
}

.page-header-kicker {
    font-size: 0.72rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    color: #4ADE80;
    margin-bottom: 0.3rem;
}

.page-header-title {
    font-family: 'IBM Plex Sans', 'Inter', sans-serif;
    font-size: 1.7rem;
    font-weight: 700;
    color: #F2F4F5;
    margin: 0 0 0.3rem 0;
}

.page-header-desc {
    font-size: 0.94rem;
    color: #9AA3AD;
    margin: 0;
}

/* Feature cards */
.feature-card {
    background: var(--surface-1);
    border: 1px solid var(--border-subtle);
    box-shadow: 0 8px 22px rgba(0, 0, 0, 0.35);
    border-radius: 14px;
    padding: 1.4rem;
    height: 100%;
    transition: border-color 0.2s ease, transform 0.2s ease;
}

.feature-card:hover {
    transform: translateY(-2px);
    border-color: #38414A;
}

.feature-icon-wrap {
    width: 42px;
    height: 42px;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    margin-bottom: 0.95rem;
    border: 1px solid rgba(255, 255, 255, 0.08);
}

.feature-title {
    font-family: 'IBM Plex Sans', 'Inter', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
    color: #F2F4F5;
    margin-bottom: 0.45rem;
}

.feature-desc {
    font-size: 0.9rem;
    line-height: 1.55;
    color: #9AA3AD;
    margin: 0;
}

/* KPI Metric Cards */
.kpi-card {
    background: var(--surface-1);
    border: 1px solid var(--border-subtle);
    box-shadow: 0 6px 18px rgba(0, 0, 0, 0.32);
    border-radius: 12px;
    padding: 1.1rem 1.2rem;
    transition: border-color 0.18s ease;
}

.kpi-card:hover {
    border-color: var(--border-strong);
}

.kpi-label {
    font-size: 0.75rem;
    font-weight: 600;
    color: #9AA3AD;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    margin-bottom: 0.35rem;
}

.kpi-value {
    font-family: 'IBM Plex Sans', 'Inter', sans-serif;
    font-size: 1.75rem;
    font-weight: 700;
    color: #F2F4F5;
    line-height: 1.15;
}

.kpi-sub {
    font-size: 0.79rem;
    color: #848E99;
    margin-top: 0.28rem;
}

/* Streamlit Buttons */
.stButton > button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    padding: 0.54rem 1.15rem !important;
    border: 1px solid #2C333B !important;
    background: #161A1E !important;
    color: #E8ECEF !important;
    transition: all 0.18s ease !important;
}

.stButton > button:hover {
    border-color: #B91C1C !important;
    background: #1E1719 !important;
    color: #FFFFFF !important;
}

.stButton > button[kind="primary"] {
    background: linear-gradient(135deg, #166534 0%, #14532D 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid #22995A !important;
    box-shadow: 0 6px 16px rgba(20, 83, 45, 0.35) !important;
}

.stButton > button[kind="primary"]:hover {
    background: linear-gradient(135deg, #1A7A40 0%, #166534 100%) !important;
    border-color: #34D399 !important;
    color: #FFFFFF !important;
}

.stButton > button[kind="primary"] p {
    color: #FFFFFF !important;
}

.stDownloadButton > button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    background: #161A1E !important;
    color: #F2F4F5 !important;
    border: 1px solid #1F7A4C !important;
    padding: 0.54rem 1.15rem !important;
}

.stDownloadButton > button:hover {
    background: #14532D !important;
    border-color: #34D399 !important;
}

/* Textarea & Inputs */
.stTextArea textarea, .stTextInput input {
    background: #121518 !important;
    border: 1px solid #2A3138 !important;
    border-radius: 10px !important;
    color: #F2F4F5 !important;
    padding: 0.85rem 1rem !important;
}

.stTextArea textarea::placeholder, .stTextInput input::placeholder {
    color: #6B747E !important;
}

.stTextArea textarea:focus, .stTextInput input:focus {
    border-color: #1F7A4C !important;
    box-shadow: 0 0 0 2px rgba(31, 122, 76, 0.28) !important;
}

/* Prediction Result Card */
.result-card {
    border-radius: 14px;
    padding: 1.55rem;
    box-shadow: 0 12px 28px rgba(0, 0, 0, 0.38);
    margin-top: 1rem;
    margin-bottom: 1rem;
}

.result-badge {
    display: inline-block;
    padding: 0.3rem 0.78rem;
    border-radius: 6px;
    font-size: 0.76rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

.token-chip {
    display: inline-block;
    background: #18221D;
    color: #A7F3D0;
    border: 1px solid #1F7A4C;
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    font-size: 0.78rem;
    font-weight: 500;
    margin: 0.18rem 0.25rem 0.18rem 0;
}

/* Dataframes, Charts & Expanders */
[data-testid="stDataFrame"] {
    background: #131619;
    border-radius: 12px;
    border: 1px solid var(--border-subtle);
    padding: 0.3rem;
}

div[data-testid="stPlotlyChart"] {
    background: #131619;
    border: 1px solid var(--border-subtle);
    box-shadow: 0 8px 20px rgba(0, 0, 0, 0.32);
    border-radius: 14px;
    padding: 0.5rem 0.65rem;
}

[data-testid="stExpander"] {
    background: #131619 !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 12px !important;
}

/* Responsive adjustments */
@media (max-width: 768px) {
    .block-container {
        padding-top: 1.2rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }
    .hero-shell {
        padding: 1.4rem 1.2rem;
    }
    .hero-title {
        font-size: 1.85rem;
    }
    .page-header {
        padding: 1.1rem 1.15rem;
    }
    .page-header-title {
        font-size: 1.38rem;
    }
}
</style>
""")


def get_logo_svg(size: int = 38) -> str:
    """Return a clean geometric brand mark for ReviewIQ in black, red, and dark green."""
    return clean_html(f"""
    <svg width="{size}" height="{size}" viewBox="0 0 48 48" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect x="2" y="2" width="44" height="44" rx="10" fill="#131619" stroke="#2D343C" stroke-width="2"/>
        <rect x="11" y="25" width="6" height="11" rx="2" fill="#B91C1C"/>
        <rect x="21" y="18" width="6" height="18" rx="2" fill="#E2E8F0"/>
        <rect x="31" y="11" width="6" height="25" rx="2" fill="#1F7A4C"/>
    </svg>
    """)


def get_hero_illustration_svg() -> str:
    """Return a crisp, minimalist dark analytics panel preview in black, red, and dark green."""
    return clean_html("""
    <svg viewBox="0 0 460 320" width="100%" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect x="10" y="10" width="440" height="300" rx="14" fill="#111417" stroke="#252B31" stroke-width="1.5"/>
        <rect x="10" y="10" width="440" height="36" rx="14" fill="#161A1E"/>
        <rect x="10" y="34" width="440" height="12" fill="#161A1E"/>
        <line x1="10" y1="46" x2="450" y2="46" stroke="#252B31" stroke-width="1"/>
        <circle cx="30" cy="28" r="4.5" fill="#B91C1C"/>
        <circle cx="45" cy="28" r="4.5" fill="#4B5563"/>
        <circle cx="60" cy="28" r="4.5" fill="#1F7A4C"/>
        <text x="82" y="32" font-family="Inter, sans-serif" font-size="11" font-weight="600" fill="#9AA3AD">Classification Telemetry</text>
        <rect x="28" y="64" width="128" height="62" rx="10" fill="#161B19" stroke="#1F7A4C" stroke-width="1"/>
        <text x="40" y="84" font-family="Inter, sans-serif" font-size="9.5" font-weight="600" fill="#86EFAC">POSITIVE (HIGH)</text>
        <text x="40" y="110" font-family="IBM Plex Sans, sans-serif" font-size="20" font-weight="700" fill="#F2F4F5">4–5 Stars</text>
        <rect x="166" y="64" width="128" height="62" rx="10" fill="#171A1E" stroke="#323A42" stroke-width="1"/>
        <text x="178" y="84" font-family="Inter, sans-serif" font-size="9.5" font-weight="600" fill="#CBD5E1">NEUTRAL (MEDIUM)</text>
        <text x="178" y="110" font-family="IBM Plex Sans, sans-serif" font-size="20" font-weight="700" fill="#F2F4F5">3 Stars</text>
        <rect x="304" y="64" width="128" height="62" rx="10" fill="#1D1315" stroke="#B91C1C" stroke-width="1"/>
        <text x="316" y="84" font-family="Inter, sans-serif" font-size="9.5" font-weight="600" fill="#FCA5A5">NEGATIVE (LOW)</text>
        <text x="316" y="110" font-family="IBM Plex Sans, sans-serif" font-size="20" font-weight="700" fill="#F2F4F5">1–2 Stars</text>
        <rect x="28" y="142" width="404" height="92" rx="10" fill="#15191D" stroke="#252B31" stroke-width="1"/>
        <text x="44" y="164" font-family="Inter, sans-serif" font-size="10.5" font-weight="600" fill="#E2E8F0">Sample Pipeline Output</text>
        <text x="44" y="186" font-family="Inter, sans-serif" font-size="9.5" fill="#9AA3AD">Positive share</text>
        <rect x="138" y="177" width="270" height="10" rx="4" fill="#1F242A"/>
        <rect x="138" y="177" width="210" height="10" rx="4" fill="#1F7A4C"/>
        <text x="44" y="212" font-family="Inter, sans-serif" font-size="9.5" fill="#9AA3AD">Negative share</text>
        <rect x="138" y="203" width="270" height="10" rx="4" fill="#1F242A"/>
        <rect x="138" y="203" width="98" height="10" rx="4" fill="#B91C1C"/>
        <rect x="28" y="248" width="404" height="44" rx="10" fill="#0F1315" stroke="#252B31" stroke-width="1"/>
        <rect x="42" y="261" width="58" height="18" rx="4" fill="#14532D"/>
        <text x="71" y="274" text-anchor="middle" font-family="Inter, sans-serif" font-size="9.5" font-weight="700" fill="#A7F3D0">HIGH</text>
        <text x="114" y="274" font-family="Inter, sans-serif" font-size="10.5" font-weight="500" fill="#E8ECEF">"Excellent product and amazing quality"</text>
    </svg>
    """)


def render_page_header(kicker: str, title: str, description: str) -> str:
    """Return HTML for a consistent dark page header banner."""
    return clean_html(f"""
    <div class="page-header">
        <div class="page-header-kicker">{html.escape(kicker)}</div>
        <div class="page-header-title">{html.escape(title)}</div>
        <p class="page-header-desc">{html.escape(description)}</p>
    </div>
    """)


def render_kpi_card(label: str, value: str, subtitle: str = "") -> str:
    """Return HTML for a styled dark KPI metric card."""
    sub_html = f'<div class="kpi-sub">{html.escape(subtitle)}</div>' if subtitle else ""
    return clean_html(f"""
    <div class="kpi-card">
        <div class="kpi-label">{html.escape(label)}</div>
        <div class="kpi-value">{html.escape(value)}</div>
        {sub_html}
    </div>
    """)


def render_feature_card(icon_svg: str, bg_color: str, title: str, description: str) -> str:
    """Return HTML for one of the Home page feature cards."""
    return clean_html(f"""
    <div class="feature-card">
        <div class="feature-icon-wrap" style="background: {bg_color};">
            {icon_svg}
        </div>
        <div class="feature-title">{html.escape(title)}</div>
        <p class="feature-desc">{html.escape(description)}</p>
    </div>
    """)


def render_token_chips(tokens: List[str]) -> str:
    """Render vocabulary tokens matched by the TF-IDF vectorizer as dark green pills."""
    if not tokens:
        return '<span style="color:#9AA3AD;font-size:0.86rem;">No exact vocabulary tokens from the training set matched this input.</span>'
    return "".join(f'<span class="token-chip">{html.escape(t)}</span>' for t in tokens)


def get_feature_icons() -> Dict[str, str]:
    """Return crisp minimal SVG icons in dark green, red, and slate."""
    return {
        "ai": clean_html("""
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
            <path d="M4 7H20M4 12H14M4 17H10" stroke="#4ADE80" stroke-width="2" stroke-linecap="round"/>
            <circle cx="18" cy="15" r="3" stroke="#4ADE80" stroke-width="2"/>
        </svg>
        """),
        "sentiment": clean_html("""
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
            <path d="M4 6C4 4.89543 4.89543 4 6 4H18C19.1046 4 20 4.89543 20 6V14C20 15.1046 19.1046 16 18 16H9L5 19.5V16H6" stroke="#F87171" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <path d="M8.5 10H15.5" stroke="#F87171" stroke-width="2" stroke-linecap="round"/>
        </svg>
        """),
        "analytics": clean_html("""
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
            <rect x="4" y="12" width="4" height="7" rx="1" fill="#F87171"/>
            <rect x="10" y="8" width="4" height="11" rx="1" fill="#CBD5E1"/>
            <rect x="16" y="5" width="4" height="14" rx="1" fill="#4ADE80"/>
        </svg>
        """),
    }
