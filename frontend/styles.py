"""
Living Morphic Design System for NexStock Enterprise Suite.
Features adaptive component morphology, living ambient gradients, proximity-sensing physics,
responsive typography, and fluid shape-shifting interface architecture.
"""

FORMAL_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;0,800;1,400&family=JetBrains+Mono:wght@400;500;600;700&display=swap');

/* Living Canvas & Ambient Fluid Shifting Keyframes */
@keyframes livingCanvas {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

@keyframes morphPulse {
    0%, 100% { transform: scale(1); opacity: 0.85; filter: drop-shadow(0 0 8px rgba(56, 189, 248, 0.35)); }
    50% { transform: scale(1.05); opacity: 1; filter: drop-shadow(0 0 18px rgba(56, 189, 248, 0.7)); }
}

@keyframes beaconPulseGreen {
    0% { transform: scale(0.92); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.7); }
    70% { transform: scale(1); box-shadow: 0 0 0 10px rgba(16, 185, 129, 0); }
    100% { transform: scale(0.92); box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
}

@keyframes beaconPulseRed {
    0% { transform: scale(0.92); box-shadow: 0 0 0 0 rgba(239, 68, 68, 0.8); }
    70% { transform: scale(1); box-shadow: 0 0 0 12px rgba(239, 68, 68, 0); }
    100% { transform: scale(0.92); box-shadow: 0 0 0 0 rgba(239, 68, 68, 0); }
}

@keyframes auraShift {
    0% { background-position: 0% 0%; }
    50% { background-position: 100% 100%; }
    100% { background-position: 0% 0%; }
}

@keyframes cardEntrance {
    from { opacity: 0; transform: translateY(12px) scale(0.98); }
    to { opacity: 1; transform: translateY(0) scale(1); }
}

/* Base living typography */
html, body, [class*="css"], .stMarkdown {
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif !important;
    color: #F8FAFC;
    letter-spacing: -0.012em;
}

/* Living Ambient Canvas */
.stApp {
    background: radial-gradient(circle at 12% 15%, #0F172A 0%, #070B16 55%, #03050C 100%) !important;
    background-size: 200% 200% !important;
    animation: livingCanvas 30s ease infinite alternate !important;
}

/* Adaptive Frosted Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, rgba(11, 17, 32, 0.92) 0%, rgba(6, 10, 20, 0.96) 100%) !important;
    backdrop-filter: blur(24px) !important;
    -webkit-backdrop-filter: blur(24px) !important;
    border-right: 1px solid rgba(51, 65, 85, 0.45) !important;
    box-shadow: 4px 0 24px rgba(0, 0, 0, 0.4) !important;
}

section[data-testid="stSidebar"] > div {
    padding-top: 1.4rem;
}

/* Morphic Hero Header Banner */
.morphic-header {
    background: linear-gradient(135deg, rgba(17, 24, 39, 0.82) 0%, rgba(30, 41, 59, 0.60) 45%, rgba(15, 23, 42, 0.92) 100%);
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    border: 1px solid rgba(59, 130, 246, 0.32);
    border-radius: 16px;
    padding: 24px 32px;
    margin-bottom: 22px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 14px 40px rgba(0, 0, 0, 0.45), inset 0 1px 0 rgba(255, 255, 255, 0.1);
    position: relative;
    overflow: hidden;
    transition: all 0.45s cubic-bezier(0.16, 1, 0.3, 1);
}

.morphic-header:hover {
    border-color: rgba(96, 165, 250, 0.6);
    box-shadow: 0 20px 50px rgba(37, 99, 235, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.16);
    transform: translateY(-2px);
}

.morphic-header::after {
    content: '';
    position: absolute;
    top: -50%; right: -15%;
    width: 480px; height: 320px;
    background: radial-gradient(circle, rgba(56, 189, 248, 0.16) 0%, rgba(37, 99, 235, 0.05) 50%, transparent 70%);
    pointer-events: none;
    animation: morphPulse 8s ease-in-out infinite;
}

.corp-title {
    font-size: 1.9rem;
    font-weight: 800;
    color: #FFFFFF;
    letter-spacing: -0.035em;
    margin: 0;
    line-height: 1.2;
    display: flex;
    align-items: center;
    gap: 12px;
}

.corp-title-badge {
    background: linear-gradient(135deg, #2563EB 0%, #3B82F6 100%);
    color: #FFFFFF;
    font-size: 0.68rem;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 6px;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    box-shadow: 0 2px 10px rgba(37, 99, 235, 0.45);
}

.corp-sub {
    font-size: 0.88rem;
    color: #94A3B8;
    margin-top: 6px;
    font-weight: 400;
}

/* Living Status Pill */
.morphic-status-pill {
    background: rgba(30, 41, 59, 0.7);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(56, 189, 248, 0.35);
    border-radius: 8px;
    padding: 7px 16px;
    font-size: 0.75rem;
    font-weight: 600;
    color: #38BDF8;
    font-family: 'JetBrains Mono', monospace;
    display: inline-flex;
    align-items: center;
    gap: 9px;
    box-shadow: 0 4px 14px rgba(0, 0, 0, 0.25);
    transition: all 0.3s ease;
}

.morphic-status-pill:hover {
    border-color: #38BDF8;
    background: rgba(30, 41, 59, 0.95);
    box-shadow: 0 0 20px rgba(56, 189, 248, 0.35);
    transform: scale(1.02);
}

/* Adaptive Smart Dock / Living Navigation Strip */
.smart-dock {
    background: linear-gradient(135deg, rgba(30, 41, 59, 0.75) 0%, rgba(15, 23, 42, 0.85) 100%);
    backdrop-filter: blur(16px);
    border: 1px solid rgba(59, 130, 246, 0.28);
    border-radius: 12px;
    padding: 12px 18px;
    margin-bottom: 22px;
    display: flex;
    justify-content: space-between;
    align-items: center;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25);
    flex-wrap: wrap;
    gap: 10px;
}

.dock-left {
    display: flex;
    align-items: center;
    gap: 12px;
}

.dock-title {
    font-size: 0.76rem;
    font-weight: 800;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.1em;
    display: flex;
    align-items: center;
    gap: 6px;
}

.dock-chip {
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(51, 65, 85, 0.65);
    border-radius: 6px;
    padding: 4px 11px;
    font-size: 0.72rem;
    font-weight: 600;
    color: #E2E8F0;
    display: inline-flex;
    align-items: center;
    gap: 6px;
    transition: all 0.2s ease;
}

.dock-chip:hover {
    background: rgba(37, 99, 235, 0.2);
    border-color: #3B82F6;
    color: #93C5FD;
    transform: translateY(-1px);
}

.dock-chip.active {
    background: rgba(37, 99, 235, 0.3);
    border-color: #60A5FA;
    color: #BFDBFE;
    font-weight: 700;
}

/* Proximity-Sensing Morphic Cards */
.morphic-card {
    background: linear-gradient(145deg, rgba(17, 24, 39, 0.80) 0%, rgba(30, 41, 59, 0.52) 100%);
    backdrop-filter: blur(16px);
    -webkit-backdrop-filter: blur(16px);
    border: 1px solid rgba(51, 65, 85, 0.55);
    border-radius: 14px;
    padding: 20px 24px;
    position: relative;
    box-shadow: 0 8px 26px rgba(0, 0, 0, 0.32);
    transition: all 0.38s cubic-bezier(0.16, 1, 0.3, 1);
    overflow: hidden;
    height: 100%;
}

.morphic-card:hover {
    transform: translateY(-5px) scale(1.018);
    border-color: rgba(96, 165, 250, 0.7);
    box-shadow: 0 20px 48px rgba(0, 0, 0, 0.55), 0 0 28px rgba(37, 99, 235, 0.26);
}

.morphic-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    border-radius: 14px 14px 0 0;
    background: linear-gradient(90deg, #3B82F6, #60A5FA);
    transition: all 0.3s ease;
}

.morphic-card.critical::before { background: linear-gradient(90deg, #EF4444, #F87171); }
.morphic-card.warning::before { background: linear-gradient(90deg, #F59E0B, #FBBF24); }
.morphic-card.success::before { background: linear-gradient(90deg, #10B981, #34D399); }
.morphic-card.purple::before { background: linear-gradient(90deg, #8B5CF6, #A78BFA); }

.morphic-card-label {
    font-size: 0.73rem;
    font-weight: 700;
    color: #94A3B8;
    text-transform: uppercase;
    letter-spacing: 0.09em;
    margin-bottom: 6px;
    transition: all 0.25s ease;
}

.morphic-card:hover .morphic-card-label {
    color: #E2E8F0;
    letter-spacing: 0.12em;
}

.morphic-card-value {
    font-size: 2.1rem;
    font-weight: 800;
    color: #FFFFFF;
    line-height: 1.1;
    letter-spacing: -0.035em;
    margin: 4px 0 6px 0;
    transition: all 0.3s ease;
}

.morphic-card:hover .morphic-card-value {
    transform: translateX(3px);
    color: #F8FAFC;
}

.morphic-card-sub {
    font-size: 0.77rem;
    color: #64748B;
    font-weight: 500;
    display: flex;
    align-items: center;
    gap: 7px;
    transition: color 0.2s ease;
}

.morphic-card:hover .morphic-card-sub {
    color: #94A3B8;
}

/* Micro-Telemetry Expanded Block */
.morphic-telemetry {
    margin-top: 14px;
    padding-top: 12px;
    border-top: 1px solid rgba(51, 65, 85, 0.4);
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    transition: all 0.3s ease;
}

.telemetry-tag {
    background: rgba(15, 23, 42, 0.85);
    border: 1px solid rgba(51, 65, 85, 0.65);
    border-radius: 6px;
    padding: 3px 9px;
    font-size: 0.70rem;
    font-weight: 600;
    color: #CBD5E1;
    font-family: 'JetBrains Mono', monospace;
    display: inline-flex;
    align-items: center;
    gap: 5px;
}

/* Live Beacon Indicators */
.beacon-dot {
    width: 8px;
    height: 8px;
    border-radius: 50%;
    display: inline-block;
}

.beacon-green {
    background: #10B981;
    animation: beaconPulseGreen 2s infinite;
}

.beacon-red {
    background: #EF4444;
    animation: beaconPulseRed 1.6s infinite;
}

.beacon-amber {
    background: #F59E0B;
    box-shadow: 0 0 10px #F59E0B;
}

/* Morphic Status Badges */
.badge-critical {
    background: rgba(239, 68, 68, 0.18);
    color: #FCA5A5;
    border: 1px solid rgba(239, 68, 68, 0.55);
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 0.73rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    box-shadow: 0 2px 10px rgba(239, 68, 68, 0.25);
}

.badge-reorder {
    background: rgba(245, 158, 11, 0.18);
    color: #FCD34D;
    border: 1px solid rgba(245, 158, 11, 0.55);
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 0.73rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    box-shadow: 0 2px 10px rgba(245, 158, 11, 0.25);
}

.badge-healthy {
    background: rgba(16, 185, 129, 0.18);
    color: #6EE7B7;
    border: 1px solid rgba(16, 185, 129, 0.55);
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 0.73rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    box-shadow: 0 2px 10px rgba(16, 185, 129, 0.25);
}

.badge-overstock {
    background: rgba(99, 102, 241, 0.18);
    color: #C7D2FE;
    border: 1px solid rgba(99, 102, 241, 0.55);
    border-radius: 6px;
    padding: 4px 10px;
    font-size: 0.73rem;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    box-shadow: 0 2px 10px rgba(99, 102, 241, 0.25);
}

/* Living Morphic Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(15, 23, 42, 0.88) !important;
    backdrop-filter: blur(14px) !important;
    border-radius: 14px;
    padding: 6px;
    gap: 6px;
    border: 1px solid rgba(51, 65, 85, 0.6) !important;
    box-shadow: 0 8px 24px rgba(0, 0, 0, 0.3);
}

.stTabs [data-baseweb="tab"] {
    border-radius: 10px;
    color: #94A3B8 !important;
    font-weight: 600;
    font-size: 0.84rem;
    padding: 10px 18px;
    border: none !important;
    transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.stTabs [data-baseweb="tab"]:hover {
    color: #F8FAFC !important;
    background: rgba(30, 41, 59, 0.7) !important;
    transform: translateY(-1px);
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #1E293B 0%, #172554 100%) !important;
    color: #38BDF8 !important;
    font-weight: 700;
    border: 1px solid rgba(56, 189, 248, 0.45) !important;
    box-shadow: 0 4px 18px rgba(37, 99, 235, 0.4) !important;
}

/* Living Shape-Shifting Buttons */
.stButton > button {
    background: linear-gradient(135deg, #2563EB 0%, #1D4ED8 100%) !important;
    color: #FFFFFF !important;
    border: 1px solid #3B82F6 !important;
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 0.85rem !important;
    padding: 10px 22px !important;
    transition: all 0.28s cubic-bezier(0.16, 1, 0.3, 1) !important;
    box-shadow: 0 4px 14px rgba(37, 99, 235, 0.38) !important;
}

.stButton > button:hover {
    background: linear-gradient(135deg, #3B82F6 0%, #2563EB 100%) !important;
    border-color: #93C5FD !important;
    transform: translateY(-2px) scale(1.02) !important;
    box-shadow: 0 8px 28px rgba(37, 99, 235, 0.55) !important;
}

/* Dataframe & Tables */
div[data-testid="stDataFrame"] {
    border: 1px solid rgba(51, 65, 85, 0.6) !important;
    border-radius: 12px !important;
    overflow: hidden;
    background: rgba(15, 23, 42, 0.85) !important;
    backdrop-filter: blur(14px) !important;
    box-shadow: 0 6px 20px rgba(0, 0, 0, 0.25);
}

/* Sidebar header */
.sidebar-header {
    font-size: 0.72rem;
    font-weight: 800;
    color: #64748B;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    margin: 20px 0 8px 0;
}

/* Living Alert Container */
.alert-container {
    background: linear-gradient(135deg, rgba(239, 68, 68, 0.18) 0%, rgba(185, 28, 28, 0.10) 100%);
    border: 1px solid rgba(239, 68, 68, 0.55);
    border-radius: 14px;
    padding: 18px 24px;
    margin-bottom: 24px;
    display: flex;
    align-items: center;
    gap: 16px;
    box-shadow: 0 6px 24px rgba(239, 68, 68, 0.2);
    animation: morphPulse 5s ease-in-out infinite;
}

.alert-title {
    font-weight: 700;
    font-size: 0.94rem;
    color: #FCA5A5;
}

.alert-desc {
    font-size: 0.83rem;
    color: #E2E8F0;
    margin-top: 4px;
    line-height: 1.5;
}
</style>
"""

PLOT_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(15, 23, 42, 0.60)",
    font=dict(color="#94A3B8", family="Plus Jakarta Sans, sans-serif", size=11),
)

CORP_LEGEND = dict(
    bgcolor="rgba(15, 23, 42, 0.88)",
    bordercolor="rgba(51, 65, 85, 0.6)",
    borderwidth=1,
    font=dict(color="#CBD5E1", size=10),
)

AXIS_LAYOUT = dict(
    gridcolor="rgba(51, 65, 85, 0.35)",
    linecolor="#334155",
    tickfont=dict(color="#94A3B8", size=10),
    zerolinecolor="rgba(51, 65, 85, 0.6)",
)
