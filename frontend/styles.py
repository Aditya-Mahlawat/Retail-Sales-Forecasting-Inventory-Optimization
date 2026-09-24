"""
Refined Creative Corporate Design System for NexStock Enterprise.
Palantir Foundry / SAP IBP / Databricks executive analytics aesthetic.
"""

FORMAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

/* Base typography */
html, body, [class*="css"], .stMarkdown {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    color: #F1F5F9;
}

/* Background */
.stApp {
    background: radial-gradient(circle at 15% 10%, #0F172A 0%, #080D1A 60%, #050811 100%) !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0B1120 0%, #080C17 100%) !important;
    border-right: 1px solid rgba(51, 65, 85, 0.45) !important;
}

section[data-testid="stSidebar"] > div {
    padding-top: 1.2rem;
}

/* Refined Corporate Hero Banner */
.corp-header {
    background: linear-gradient(135deg, rgba(17, 24, 39, 0.85) 0%, rgba(30, 41, 59, 0.70) 50%, rgba(15, 23, 42, 0.90) 100%);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(59, 130, 246, 0.25);
    border-radius: 12px;
    padding: 24px 30px;
    margin-bottom: 24px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.05);
    position: relative;
    overflow: hidden;
}

.corp-header::after {
    content: '';
    position: absolute;
    top: 0; right: 0; bottom: 0;
    width: 250px;
    background: radial-gradient(circle at right center, rgba(59, 130, 246, 0.12) 0%, transparent 70%);
    pointer-events: none;
}

.corp-title {
    font-size: 1.75rem;
    font-weight: 800;
    color: #F8FAFC;
    letter-spacing: -0.03em;
    margin: 0;
    line-height: 1.2;
    display: flex;
    align-items: center;
    gap: 10px;
}

.corp-title-badge {
    background: linear-gradient(135deg, #2563EB, #1D4ED8);
    color: #FFFFFF;
    font-size: 0.68rem;
    font-weight: 700;
    padding: 3px 8px;
    border-radius: 4px;
    letter-spacing: 0.05em;
    text-transform: uppercase;
}

.corp-sub {
    font-size: 0.88rem;
    color: #94A3B8;
    margin-top: 5px;
    font-weight: 400;
}

.corp-pill {
    background-color: rgba(30, 41, 59, 0.85);
    border: 1px solid rgba(59, 130, 246, 0.35);
    border-radius: 6px;
    padding: 6px 14px;
    font-size: 0.74rem;
    font-weight: 600;
    color: #38BDF8;
    font-family: 'JetBrains Mono', monospace;
    display: inline-flex;
    align-items: center;
    gap: 7px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.2);
}

/* Creative Metric Cards */
.corp-card {
    background: linear-gradient(145deg, rgba(17, 24, 39, 0.85) 0%, rgba(30, 41, 59, 0.65) 100%);
    backdrop-filter: blur(8px);
    -webkit-backdrop-filter: blur(8px);
    border: 1px solid rgba(51, 65, 85, 0.5);
    border-radius: 10px;
    padding: 18px 22px;
    position: relative;
    box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25);
    transition: all 0.2s ease;
    height: 100%;
}

.corp-card:hover {
    border-color: rgba(59, 130, 246, 0.45);
    transform: translateY(-2px);
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
}

.corp-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 10px 10px 0 0;
    background: #3B82F6;
}

.corp-card.critical::before { background: #EF4444; }
.corp-card.warning::before { background: #F59E0B; }
.corp-card.success::before { background: #10B981; }
.corp-card.purple::before { background: #8B5CF6; }

.corp-card-label {
    font-size: 0.70rem;
    font-weight: 700;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-bottom: 6px;
}

.corp-card-value {
    font-size: 1.85rem;
    font-weight: 800;
    color: #F8FAFC;
    line-height: 1.1;
    letter-spacing: -0.02em;
    margin: 3px 0 6px 0;
}

.corp-card-sub {
    font-size: 0.75rem;
    color: #64748B;
    font-weight: 500;
}

/* Formal Refined Badges */
.badge-critical {
    background-color: rgba(239, 68, 68, 0.15);
    color: #FCA5A5;
    border: 1px solid rgba(239, 68, 68, 0.45);
    border-radius: 4px;
    padding: 3px 9px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}

.badge-reorder {
    background-color: rgba(245, 158, 11, 0.15);
    color: #FCD34D;
    border: 1px solid rgba(245, 158, 11, 0.45);
    border-radius: 4px;
    padding: 3px 9px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}

.badge-healthy {
    background-color: rgba(16, 185, 129, 0.15);
    color: #6EE7B7;
    border: 1px solid rgba(16, 185, 129, 0.45);
    border-radius: 4px;
    padding: 3px 9px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}

.badge-overstock {
    background-color: rgba(99, 102, 241, 0.15);
    color: #C7D2FE;
    border: 1px solid rgba(99, 102, 241, 0.45);
    border-radius: 4px;
    padding: 3px 9px;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
}

/* Refined Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(15, 23, 42, 0.95) !important;
    border-radius: 10px;
    padding: 5px;
    gap: 6px;
    border: 1px solid rgba(51, 65, 85, 0.5) !important;
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
}

.stTabs [data-baseweb="tab"] {
    border-radius: 8px;
    color: #94A3B8 !important;
    font-weight: 600;
    font-size: 0.82rem;
    padding: 9px 18px;
    border: none !important;
    transition: all 0.15s ease;
}

.stTabs [data-baseweb="tab"]:hover {
    color: #F8FAFC !important;
    background-color: rgba(30, 41, 59, 0.5) !important;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #1E293B 0%, #172033 100%) !important;
    color: #38BDF8 !important;
    font-weight: 700;
    border: 1px solid rgba(59, 130, 246, 0.4) !important;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
}

/* Refined Action Buttons */
.stButton > button {
    background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid #3B82F6 !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-size: 0.84rem !important;
    padding: 9px 20px !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 2px 6px rgba(37, 99, 235, 0.3) !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #3B82F6 0%, #2563EB 100%) !important;
    border-color: #60A5FA !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 4px 12px rgba(37, 99, 235, 0.45) !important;
}

/* Dataframe & Tables */
div[data-testid="stDataFrame"] {
    border: 1px solid rgba(51, 65, 85, 0.5) !important;
    border-radius: 10px !important;
    overflow: hidden;
    background-color: #0F172A;
}

/* Sidebar section header */
.sidebar-header {
    font-size: 0.70rem;
    font-weight: 800;
    color: #64748B;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin: 18px 0 8px 0;
}

/* Alert Container */
.alert-container {
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.12) 0%, rgba(185, 28, 28, 0.08) 100%);
    border: 1px solid rgba(239, 68, 68, 0.4);
    border-radius: 10px;
    padding: 16px 20px;
    margin-bottom: 22px;
    display: flex;
    align-items: center;
    gap: 14px;
    box-shadow: 0 4px 16px rgba(239, 68, 68, 0.1);
}

.alert-title {
    font-weight: 700;
    font-size: 0.90rem;
    color: #FCA5A5;
}

.alert-desc {
    font-size: 0.80rem;
    color: #E2E8F0;
    margin-top: 3px;
    line-height: 1.4;
}
</style>
"""

PLOT_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="#0F172A",
    font=dict(color="#94A3B8", family="Plus Jakarta Sans, sans-serif", size=11),
)

AXIS_LAYOUT = dict(
    gridcolor="#1E293B",
    linecolor="#334155",
    tickfont=dict(color="#94A3B8", size=10),
    zerolinecolor="#334155",
)
