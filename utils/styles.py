"""Central place for all CSS and theme constants."""

CATEGORY_THEMES = {
    "General Knowledge": {
        "primary": "#1a73e8",
        "light":   "#e8f0fe",
        "emoji":   "🌍",
        "gradient": "linear-gradient(135deg, #1a73e8, #0d47a1)",
    },
    "Funny Riddles": {
        "primary": "#f9a825",
        "light":   "#fffde7",
        "emoji":   "🤔",
        "gradient": "linear-gradient(135deg, #f9a825, #e65100)",
    },
    "Simple Subject Knowledge": {
        "primary": "#2e7d32",
        "light":   "#e8f5e9",
        "emoji":   "📚",
        "gradient": "linear-gradient(135deg, #2e7d32, #1b5e20)",
    },
}

DIFFICULTY_COLORS = {
    "easy":   ("#00c853", "#e8f5e9"),
    "medium": ("#ff6f00", "#fff8e1"),
    "hard":   ("#d50000", "#ffebee"),
}

GLOBAL_CSS = """
<style>
/* ── Fonts & Reset ────────────────────────────────── */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&family=Playfair+Display:wght@700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

/* ── Hide Streamlit chrome ───────────────────────── */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
.block-container {padding-top: 1rem !important;}

/* ── Scrollbar ───────────────────────────────────── */
::-webkit-scrollbar {width: 6px;}
::-webkit-scrollbar-track {background: #f1f1f1;}
::-webkit-scrollbar-thumb {background: #888; border-radius: 3px;}

/* ── Cards ───────────────────────────────────────── */
.qw-card {
    background: white;
    border-radius: 20px;
    padding: 28px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.08);
    margin-bottom: 20px;
    transition: transform 0.2s, box-shadow 0.2s;
}
.qw-card:hover {box-shadow: 0 8px 32px rgba(0,0,0,0.14);}

/* ── Hero Banner ─────────────────────────────────── */
.qw-hero {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 24px;
    padding: 60px 40px;
    text-align: center;
    color: white;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}
.qw-hero::before {
    content: '';
    position: absolute;
    top: -50%; left: -50%;
    width: 200%; height: 200%;
    background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 60%);
    animation: pulse 4s ease-in-out infinite;
}
@keyframes pulse {0%,100%{opacity:0.5;transform:scale(1);}50%{opacity:1;transform:scale(1.05);}}

.qw-hero h1 {font-size: 3.2rem; font-weight: 800; margin: 0; letter-spacing: -1px;}
.qw-hero p  {font-size: 1.2rem; opacity: 0.9; margin: 12px 0 0;}

/* ── Category Cards ──────────────────────────────── */
.cat-card {
    border-radius: 20px;
    padding: 32px 24px;
    text-align: center;
    color: white;
    cursor: pointer;
    transition: transform 0.2s, box-shadow 0.2s;
    margin-bottom: 16px;
}
.cat-card:hover {transform: translateY(-4px); box-shadow: 0 12px 40px rgba(0,0,0,0.2);}
.cat-card .icon {font-size: 3rem; margin-bottom: 12px;}
.cat-card h3 {font-size: 1.3rem; font-weight: 700; margin: 0 0 8px;}
.cat-card p  {font-size: 0.85rem; opacity: 0.85; margin: 0;}

/* ── Quiz Question ───────────────────────────────── */
.question-box {
    background: white;
    border-radius: 20px;
    padding: 32px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.08);
    margin-bottom: 24px;
}
.question-text {
    font-size: 1.3rem;
    font-weight: 600;
    color: #1a1a2e;
    margin-bottom: 24px;
    line-height: 1.6;
}

/* ── Option Buttons ──────────────────────────────── */
.stRadio > div {gap: 12px !important;}
.stRadio > div > label {
    background: white !important;
    border: 2px solid #e0e0e0 !important;
    border-radius: 14px !important;
    padding: 14px 20px !important;
    font-size: 1rem !important;
    font-weight: 500 !important;
    color: #333 !important;
    transition: all 0.2s !important;
    cursor: pointer !important;
    width: 100% !important;
}
.stRadio > div > label:hover {
    border-color: #667eea !important;
    background: #f0f0ff !important;
    transform: translateX(4px);
}

/* ── Primary Button ──────────────────────────────── */
.stButton > button {
    background: linear-gradient(135deg, #667eea, #764ba2) !important;
    color: white !important;
    border: none !important;
    border-radius: 14px !important;
    padding: 14px 32px !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.3px !important;
    transition: all 0.2s !important;
    box-shadow: 0 4px 16px rgba(102,126,234,0.4) !important;
    width: 100% !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 24px rgba(102,126,234,0.5) !important;
}

/* ── Timer Bar ───────────────────────────────────── */
.timer-bar {
    background: #f0f0f0;
    border-radius: 999px;
    height: 10px;
    overflow: hidden;
    margin-bottom: 8px;
}
.timer-fill {
    height: 100%;
    border-radius: 999px;
    transition: width 1s linear, background 1s;
}

/* ── Score Badge ─────────────────────────────────── */
.score-badge {
    font-size: 5rem;
    font-weight: 800;
    text-align: center;
    background: linear-gradient(135deg, #667eea, #764ba2);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin: 16px 0;
}

/* ── Answer Review ───────────────────────────────── */
.answer-correct {
    background: #e8f5e9;
    border-left: 5px solid #2e7d32;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 12px;
}
.answer-wrong {
    background: #ffebee;
    border-left: 5px solid #c62828;
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 12px;
}

/* ── Leaderboard ─────────────────────────────────── */
.lb-row {
    display: flex;
    align-items: center;
    background: white;
    border-radius: 14px;
    padding: 14px 20px;
    margin-bottom: 10px;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
    gap: 16px;
}
.lb-rank {
    font-size: 1.4rem;
    font-weight: 800;
    min-width: 40px;
    text-align: center;
}

/* ── Metric Cards ────────────────────────────────── */
.metric-card {
    background: white;
    border-radius: 16px;
    padding: 20px;
    text-align: center;
    box-shadow: 0 2px 12px rgba(0,0,0,0.06);
}
.metric-num {font-size: 2rem; font-weight: 800; color: #667eea;}
.metric-label {font-size: 0.8rem; color: #888; text-transform: uppercase; letter-spacing: 1px;}

/* ── Auth Form ───────────────────────────────────── */
.auth-container {
    max-width: 480px;
    margin: 0 auto;
    background: white;
    border-radius: 24px;
    padding: 40px;
    box-shadow: 0 8px 40px rgba(0,0,0,0.12);
}
.auth-title {
    font-size: 1.8rem;
    font-weight: 700;
    text-align: center;
    color: #1a1a2e;
    margin-bottom: 8px;
}
.auth-sub {
    text-align: center;
    color: #888;
    margin-bottom: 32px;
}

/* ── Streamlit input overrides ───────────────────── */
.stTextInput > div > div > input,
.stNumberInput > div > div > input,
.stSelectbox > div > div {
    border-radius: 12px !important;
    border: 2px solid #e0e0e0 !important;
    padding: 12px !important;
    font-size: 0.95rem !important;
    transition: border-color 0.2s !important;
}
.stTextInput > div > div > input:focus,
.stNumberInput > div > div > input:focus {
    border-color: #667eea !important;
    box-shadow: 0 0 0 3px rgba(102,126,234,0.15) !important;
}

/* ── Sidebar ─────────────────────────────────────── */
.css-1d391kg, [data-testid="stSidebar"] {
    background: linear-gradient(180deg, #1a1a2e 0%, #16213e 100%) !important;
}
[data-testid="stSidebar"] * {color: white !important;}
[data-testid="stSidebar"] .stSelectbox > div > div {
    background: rgba(255,255,255,0.1) !important;
    border-color: rgba(255,255,255,0.2) !important;
    color: white !important;
}

/* ── Notification ────────────────────────────────── */
.notif {
    padding: 14px 20px;
    border-radius: 12px;
    font-weight: 500;
    margin-bottom: 16px;
}
.notif-success {background: #e8f5e9; color: #2e7d32; border: 1px solid #a5d6a7;}
.notif-error   {background: #ffebee; color: #c62828; border: 1px solid #ef9a9a;}
.notif-info    {background: #e3f2fd; color: #1565c0; border: 1px solid #90caf9;}

/* ── Progress ────────────────────────────────────── */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #667eea, #764ba2) !important;
    border-radius: 999px !important;
}
</style>
"""
