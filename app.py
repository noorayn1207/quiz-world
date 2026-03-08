"""
Quiz World – Main Application
Run with:  streamlit run app.py
"""
import streamlit as st
import time
import random
from datetime import datetime

# ── Page config (must be first) ───────────────────────────────────────────────
st.set_page_config(
    page_title="Quiz World 🌍",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Internal imports ──────────────────────────────────────────────────────────
from utils.styles import GLOBAL_CSS, CATEGORY_THEMES, DIFFICULTY_COLORS
from utils.db import (
    login_user, register_user,
    get_questions, save_score, get_leaderboard, get_user_scores,
)
from utils.ml import recommend_difficulty
from utils.certificate import generate_certificate_html

# ── Inject global CSS ─────────────────────────────────────────────────────────
st.markdown(GLOBAL_CSS, unsafe_allow_html=True)

# ── Session-state defaults ────────────────────────────────────────────────────
DEFAULTS = {
    "page": "home",
    "user": None,
    "quiz_questions": None,
    "quiz_index": 0,
    "quiz_answers": [],
    "quiz_start_time": None,
    "quiz_category": None,
    "quiz_difficulty": None,
    "quiz_time_limit": 300,  # seconds
    "result": None,
}
for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ── Navigation helper ─────────────────────────────────────────────────────────
def goto(page: str):
    st.session_state.page = page
    st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════════════════════
def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div style='text-align:center; padding: 20px 0 10px;'>
            <div style='font-size:2.5rem;'>🌍</div>
            <div style='font-size:1.4rem; font-weight:800; color:white; letter-spacing:2px;'>QUIZ WORLD</div>
            <div style='font-size:0.75rem; color:rgba(255,255,255,0.5); letter-spacing:2px;'>SMART QUIZ PLATFORM</div>
        </div>
        <hr style='border-color:rgba(255,255,255,0.15); margin:16px 0;'>
        """, unsafe_allow_html=True)

        if st.session_state.user:
            u = st.session_state.user
            st.markdown(f"""
            <div style='background:rgba(255,255,255,0.1); border-radius:14px; padding:16px; margin-bottom:20px; text-align:center;'>
                <div style='font-size:2rem;'>👤</div>
                <div style='font-weight:700; font-size:1rem; color:white;'>{u['name']}</div>
                <div style='font-size:0.8rem; color:rgba(255,255,255,0.6);'>Age {u['age']}</div>
            </div>
            """, unsafe_allow_html=True)

            nav_items = [
                ("🏠", "Home",        "home"),
                ("🎯", "Take Quiz",   "categories"),
                ("🏆", "Leaderboard", "leaderboard"),
                ("📊", "My Scores",   "my_scores"),
                ("🎓", "Certificate", "certificate"),
            ]
            for icon, label, page in nav_items:
                active = st.session_state.page == page
                style = "background:rgba(255,255,255,0.18);" if active else ""
                if st.button(f"{icon}  {label}", key=f"nav_{page}", use_container_width=True):
                    goto(page)

            st.markdown("<hr style='border-color:rgba(255,255,255,0.15); margin:20px 0;'>", unsafe_allow_html=True)
            if st.button("🚪  Logout", use_container_width=True):
                for k in DEFAULTS:
                    st.session_state[k] = DEFAULTS[k]
                goto("home")
        else:
            for icon, label, page in [("🏠", "Home", "home"), ("🔑", "Login", "login"), ("📝", "Sign Up", "signup")]:
                if st.button(f"{icon}  {label}", key=f"nav_{page}", use_container_width=True):
                    goto(page)

# ══════════════════════════════════════════════════════════════════════════════
# HOME PAGE
# ══════════════════════════════════════════════════════════════════════════════
def page_home():
    st.markdown("""
    <div class='qw-hero'>
        <div style='font-size:4rem; margin-bottom:16px;'>🌍</div>
        <h1>Welcome to Quiz World</h1>
        <p>Test your knowledge · Challenge yourself · Earn certificates</p>
    </div>
    """, unsafe_allow_html=True)

    if st.session_state.user:
        u = st.session_state.user
        st.markdown(f"### 👋 Hello, {u['name']}! Ready for a challenge?")
        col1, col2, col3 = st.columns(3)
        with col1:
            if st.button("🎯  Start Quiz", use_container_width=True):
                goto("categories")
        with col2:
            if st.button("🏆  Leaderboard", use_container_width=True):
                goto("leaderboard")
        with col3:
            if st.button("📊  My Progress", use_container_width=True):
                goto("my_scores")
    else:
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🔑  Login", use_container_width=True):
                goto("login")
        with col2:
            if st.button("📝  Create Account", use_container_width=True):
                goto("signup")

    st.markdown("<br>", unsafe_allow_html=True)
    # Feature cards
    cols = st.columns(3)
    features = [
        ("🎓", "Multiple Categories", "General Knowledge, Funny Riddles, Subject Knowledge"),
        ("🤖", "AI Difficulty", "Machine-learning powered recommendations"),
        ("🏅", "Certificates", "Earn achievement certificates on completion"),
    ]
    for col, (icon, title, desc) in zip(cols, features):
        with col:
            st.markdown(f"""
            <div class='qw-card' style='text-align:center;'>
                <div style='font-size:2.5rem; margin-bottom:12px;'>{icon}</div>
                <h3 style='margin:0 0 8px; color:#1a1a2e;'>{title}</h3>
                <p style='color:#888; font-size:0.9rem; margin:0;'>{desc}</p>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
    <div class='qw-card'>
        <h3 style='color:#1a1a2e; margin-top:0;'>📖 How It Works</h3>
        <div style='display:grid; grid-template-columns: repeat(4,1fr); gap:16px; text-align:center;'>
            <div><div style='font-size:2rem;'>1️⃣</div><p style='color:#555; font-size:0.9rem;'>Create an account</p></div>
            <div><div style='font-size:2rem;'>2️⃣</div><p style='color:#555; font-size:0.9rem;'>Choose category &amp; difficulty</p></div>
            <div><div style='font-size:2rem;'>3️⃣</div><p style='color:#555; font-size:0.9rem;'>Answer 10 timed questions</p></div>
            <div><div style='font-size:2rem;'>4️⃣</div><p style='color:#555; font-size:0.9rem;'>Get your certificate!</p></div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# LOGIN PAGE
# ══════════════════════════════════════════════════════════════════════════════
def page_login():
    _, col, _ = st.columns([1, 2, 1])
    with col:
        st.markdown("""
        <div class='auth-container'>
            <div class='auth-title'>🔑 Welcome Back</div>
            <div class='auth-sub'>Login to continue your quiz journey</div>
        </div>
        """, unsafe_allow_html=True)

        with st.form("login_form"):
            username = st.text_input("Username", placeholder="Enter your username")
            password = st.text_input("Password", type="password", placeholder="Enter your password")
            submitted = st.form_submit_button("Login →")

        if submitted:
            if not username or not password:
                st.error("Please fill in all fields.")
            else:
                result = login_user(username, password)
                if result["success"]:
                    st.session_state.user = result["user"]
                    st.success(f"Welcome back, {result['user']['name']}! 🎉")
                    time.sleep(1)
                    goto("home")
                else:
                    st.error(result["message"])

        st.markdown("---")
        st.markdown("<p style='text-align:center; color:#888;'>Don't have an account?</p>", unsafe_allow_html=True)
        if st.button("Create Account →", use_container_width=True):
            goto("signup")

# ══════════════════════════════════════════════════════════════════════════════
# SIGNUP PAGE
# ══════════════════════════════════════════════════════════════════════════════
def page_signup():
    _, col, _ = st.columns([1, 2, 1])
    with col:
        st.markdown("""
        <div class='auth-title' style='text-align:center; font-size:1.8rem; font-weight:700; color:#1a1a2e; margin-bottom:24px;'>
            📝 Create Account
        </div>
        """, unsafe_allow_html=True)

        with st.form("signup_form"):
            name     = st.text_input("Full Name",  placeholder="Your full name")
            username = st.text_input("Username",   placeholder="Choose a username")
            email    = st.text_input("Email",      placeholder="your@email.com")
            age      = st.number_input("Age", min_value=5, max_value=100, value=15, step=1)
            password = st.text_input("Password",   type="password", placeholder="Choose a password")
            confirm  = st.text_input("Confirm Password", type="password", placeholder="Repeat password")
            submitted = st.form_submit_button("Create Account →")

        if submitted:
            if not all([name, username, email, password, confirm]):
                st.error("Please fill in all fields.")
            elif password != confirm:
                st.error("Passwords do not match.")
            elif len(password) < 6:
                st.error("Password must be at least 6 characters.")
            else:
                result = register_user(username, password, name, age, email)
                if result["success"]:
                    st.success("Account created! Please login.")
                    time.sleep(1)
                    goto("login")
                else:
                    st.error(result["message"])

        st.markdown("---")
        if st.button("Already have an account? Login", use_container_width=True):
            goto("login")

# ══════════════════════════════════════════════════════════════════════════════
# CATEGORY SELECTION PAGE
# ══════════════════════════════════════════════════════════════════════════════
def page_categories():
    if not st.session_state.user:
        st.warning("Please login first.")
        goto("login")
        return

    u = st.session_state.user
    st.markdown("## 🎯 Choose Your Quiz")

    # AI recommendation
    rec = recommend_difficulty(u["username"], int(u["age"]), "General Knowledge")
    st.markdown(f"""
    <div class='notif notif-info'>
        🤖 <strong>AI Recommendation:</strong> Based on your profile, we suggest <strong>{rec.capitalize()}</strong> difficulty.
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📚 Select Category")
    cats = list(CATEGORY_THEMES.keys())
    cols = st.columns(3)
    for i, (cat, col) in enumerate(zip(cats, cols)):
        t = CATEGORY_THEMES[cat]
        with col:
            st.markdown(f"""
            <div class='cat-card' style='background:{t["gradient"]};'>
                <div class='icon'>{t["emoji"]}</div>
                <h3>{cat}</h3>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Select {t['emoji']}", key=f"cat_{i}", use_container_width=True):
                st.session_state.quiz_category = cat
                st.rerun()

    if st.session_state.quiz_category:
        cat = st.session_state.quiz_category
        t   = CATEGORY_THEMES[cat]
        st.markdown(f"### ⚡ Difficulty — *{cat}*")

        diff_cols = st.columns(3)
        diffs = ["easy", "medium", "hard"]
        icons = ["🟢", "🟡", "🔴"]
        descs = ["For beginners", "Some challenge", "Expert level"]

        for dcol, d, icon, desc in zip(diff_cols, diffs, icons, descs):
            with dcol:
                dc, dl = DIFFICULTY_COLORS[d]
                st.markdown(f"""
                <div style='background:{dl}; border:2px solid {dc}; border-radius:16px; padding:20px;
                            text-align:center; margin-bottom:12px;'>
                    <div style='font-size:2rem;'>{icon}</div>
                    <div style='font-weight:700; color:{dc}; text-transform:uppercase;'>{d}</div>
                    <div style='font-size:0.8rem; color:#666;'>{desc}</div>
                </div>
                """, unsafe_allow_html=True)
                if st.button(f"Start {d.capitalize()}", key=f"diff_{d}", use_container_width=True):
                    start_quiz(cat, d)

def start_quiz(category, difficulty):
    u   = st.session_state.user
    qs  = get_questions(category, difficulty, int(u["age"]), n=10)
    if qs.empty:
        st.error("No questions found for this selection. Try a different category or difficulty.")
        return
    st.session_state.quiz_questions   = qs
    st.session_state.quiz_index       = 0
    st.session_state.quiz_answers     = []
    st.session_state.quiz_start_time  = time.time()
    st.session_state.quiz_category    = category
    st.session_state.quiz_difficulty  = difficulty
    st.session_state.quiz_time_limit  = len(qs) * 30  # 30s per question
    goto("quiz")

# ══════════════════════════════════════════════════════════════════════════════
# QUIZ PAGE
# ══════════════════════════════════════════════════════════════════════════════
def page_quiz():
    if not st.session_state.user or st.session_state.quiz_questions is None:
        goto("categories")
        return

    qs    = st.session_state.quiz_questions
    idx   = st.session_state.quiz_index
    total = len(qs)
    limit = st.session_state.quiz_time_limit
    elapsed = time.time() - st.session_state.quiz_start_time
    remaining = max(0, limit - elapsed)

    # ── Time expired ──────────────────────────────────────────────────────────
    if remaining <= 0 and idx < total:
        # auto-submit blank answers for remaining questions
        while len(st.session_state.quiz_answers) < total:
            st.session_state.quiz_answers.append(None)
        finish_quiz()
        return

    cat = st.session_state.quiz_category
    t   = CATEGORY_THEMES[cat]

    # ── Header ────────────────────────────────────────────────────────────────
    col_prog, col_time = st.columns([3, 1])
    with col_prog:
        pct = idx / total
        st.markdown(f"**Question {idx + 1} of {total}**")
        st.progress(pct)
    with col_time:
        mins = int(remaining // 60)
        secs = int(remaining % 60)
        color = "#d50000" if remaining < 30 else "#2e7d32"
        st.markdown(f"""
        <div style='background:{color}1a; border:2px solid {color}; border-radius:14px;
                    padding:10px 16px; text-align:center; margin-top:4px;'>
            <div style='font-size:1.4rem; font-weight:800; color:{color};'>⏱ {mins:02d}:{secs:02d}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Question card ─────────────────────────────────────────────────────────
    q = qs.iloc[idx]
    st.markdown(f"""
    <div class='question-box'>
        <div style='display:flex; gap:12px; align-items:flex-start;'>
            <div style='background:{t["gradient"]}; color:white; border-radius:12px;
                        padding:8px 14px; font-weight:800; font-size:1rem; white-space:nowrap;'>
                Q{idx+1}
            </div>
            <div class='question-text'>{q['question']}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    options = {
        "A": q["option_a"],
        "B": q["option_b"],
        "C": q["option_c"],
        "D": q["option_d"],
    }
    choice = st.radio(
        "Select your answer:",
        list(options.keys()),
        format_func=lambda k: f"{k}.  {options[k]}",
        key=f"q_{idx}",
        label_visibility="collapsed",
    )

    st.markdown("<br>", unsafe_allow_html=True)
    col_l, col_r = st.columns([1, 1])
    with col_l:
        if idx > 0:
            if st.button("← Previous", use_container_width=True):
                if st.session_state.quiz_answers:
                    st.session_state.quiz_answers.pop()
                st.session_state.quiz_index -= 1
                st.rerun()
    with col_r:
        label = "Finish Quiz 🎉" if idx == total - 1 else "Next →"
        if st.button(label, use_container_width=True):
            st.session_state.quiz_answers.append(choice)
            if idx + 1 >= total:
                finish_quiz()
            else:
                st.session_state.quiz_index += 1
                st.rerun()

    # Auto-refresh for timer
    time.sleep(1)
    st.rerun()

def finish_quiz():
    qs       = st.session_state.quiz_questions
    answers  = st.session_state.quiz_answers
    elapsed  = time.time() - st.session_state.quiz_start_time
    correct  = 0
    review   = []

    for i, row in qs.iterrows():
        ans = answers[i] if i < len(answers) else None
        is_correct = ans == row["correct"]
        if is_correct:
            correct += 1
        review.append({
            "question":    row["question"],
            "user_answer": ans,
            "correct":     row["correct"],
            "options":     {"A": row["option_a"], "B": row["option_b"], "C": row["option_c"], "D": row["option_d"]},
            "explanation": row["explanation"],
            "is_correct":  is_correct,
        })

    total = len(qs)
    score = (correct / total) * 100 if total else 0

    u = st.session_state.user
    save_score(
        u["username"], u["name"],
        st.session_state.quiz_category,
        st.session_state.quiz_difficulty,
        score, correct, total, int(elapsed),
    )

    st.session_state.result = {
        "score":    score,
        "correct":  correct,
        "total":    total,
        "elapsed":  int(elapsed),
        "review":   review,
        "category": st.session_state.quiz_category,
        "difficulty": st.session_state.quiz_difficulty,
    }
    goto("result")

# ══════════════════════════════════════════════════════════════════════════════
# RESULT PAGE
# ══════════════════════════════════════════════════════════════════════════════
def page_result():
    if not st.session_state.result:
        goto("home")
        return

    r    = st.session_state.result
    u    = st.session_state.user
    cat  = r["category"]
    t    = CATEGORY_THEMES[cat]
    score = r["score"]

    # ── Hero ──────────────────────────────────────────────────────────────────
    emoji = "🏆" if score >= 90 else "🥈" if score >= 70 else "💡" if score >= 50 else "📚"
    msg   = "Outstanding! 🎉" if score >= 90 else "Well Done! 👏" if score >= 70 else "Good Try! 💪" if score >= 50 else "Keep Practicing! 📖"
    st.markdown(f"""
    <div class='qw-hero'>
        <div style='font-size:4rem;'>{emoji}</div>
        <h1 style='font-size:2rem;'>{msg}</h1>
    </div>
    """, unsafe_allow_html=True)

    # ── Score ─────────────────────────────────────────────────────────────────
    st.markdown(f"<div class='score-badge'>{score:.0f}%</div>", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    metrics = [
        ("✅ Correct",  r["correct"]),
        ("❌ Wrong",    r["total"] - r["correct"]),
        ("📝 Total",    r["total"]),
        ("⏱ Time",     f"{r['elapsed']//60}m {r['elapsed']%60}s"),
    ]
    for col, (label, val) in zip([col1, col2, col3, col4], metrics):
        with col:
            st.markdown(f"""
            <div class='metric-card'>
                <div class='metric-num'>{val}</div>
                <div class='metric-label'>{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Actions ───────────────────────────────────────────────────────────────
    col_a, col_b, col_c = st.columns(3)
    with col_a:
        if st.button("🎓 Get Certificate", use_container_width=True):
            goto("certificate")
    with col_b:
        if st.button("🏆 Leaderboard", use_container_width=True):
            goto("leaderboard")
    with col_c:
        if st.button("🔄 Try Again", use_container_width=True):
            goto("categories")

    # ── Review ────────────────────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("### 📋 Answer Review")
    for i, item in enumerate(r["review"]):
        cls  = "answer-correct" if item["is_correct"] else "answer-wrong"
        icon = "✅" if item["is_correct"] else "❌"
        user_opt = item["options"].get(item["user_answer"], "No answer") if item["user_answer"] else "No answer"
        corr_opt = item["options"].get(item["correct"], "")
        st.markdown(f"""
        <div class='{cls}'>
            <strong>{icon} Q{i+1}:</strong> {item['question']}<br>
            <span style='color:#555;'>Your answer: <strong>{item['user_answer']} – {user_opt}</strong></span><br>
            {'<span style="color:#2e7d32;">✔ Correct!</span>' if item['is_correct']
             else f'<span style="color:#c62828;">Correct: {item["correct"]} – {corr_opt}</span>'}<br>
            <details><summary style='cursor:pointer; color:#888; font-size:0.85rem;'>💡 Explanation</summary>
            <p style='margin:8px 0 0; color:#555;'>{item['explanation']}</p></details>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# LEADERBOARD PAGE
# ══════════════════════════════════════════════════════════════════════════════
def page_leaderboard():
    st.markdown("## 🏆 Leaderboard")

    cats = ["All"] + list(CATEGORY_THEMES.keys())
    sel_cat = st.selectbox("Filter by category", cats)

    df = get_leaderboard(sel_cat, n=20)

    if df.empty:
        st.info("No scores yet. Be the first to take a quiz!")
        return

    medal = {0: "🥇", 1: "🥈", 2: "🥉"}
    for i, row in df.iterrows():
        rank_icon = medal.get(i, f"#{i+1}")
        dc, dl = DIFFICULTY_COLORS.get(row["difficulty"], ("#888", "#f5f5f5"))
        st.markdown(f"""
        <div class='lb-row'>
            <div class='lb-rank'>{rank_icon}</div>
            <div style='flex:1;'>
                <div style='font-weight:700; color:#1a1a2e;'>{row['name']}</div>
                <div style='font-size:0.8rem; color:#888;'>{row['category']}</div>
            </div>
            <div style='background:{dl}; color:{dc}; padding:4px 12px; border-radius:999px;
                        font-size:0.8rem; font-weight:600; border:1px solid {dc};'>
                {row['difficulty'].capitalize()}
            </div>
            <div style='font-size:1.4rem; font-weight:800; color:#667eea; min-width:64px; text-align:right;'>
                {row['score']:.0f}%
            </div>
        </div>
        """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# MY SCORES PAGE
# ══════════════════════════════════════════════════════════════════════════════
def page_my_scores():
    if not st.session_state.user:
        goto("login")
        return

    import plotly.graph_objects as go
    import plotly.express as px

    u  = st.session_state.user
    df = get_user_scores(u["username"])

    st.markdown(f"## 📊 {u['name']}'s Progress")

    if df.empty:
        st.info("No quiz attempts yet. Take your first quiz!")
        if st.button("Start Quiz →", use_container_width=True):
            goto("categories")
        return

    # Summary metrics
    col1, col2, col3, col4 = st.columns(4)
    metrics = [
        ("Quizzes Taken", len(df), "📝"),
        ("Avg Score",     f"{df['score'].mean():.1f}%", "📈"),
        ("Best Score",    f"{df['score'].max():.0f}%",  "🏆"),
        ("Categories",    df['category'].nunique(),      "🌍"),
    ]
    for col, (label, val, icon) in zip([col1, col2, col3, col4], metrics):
        with col:
            st.markdown(f"""
            <div class='metric-card'>
                <div style='font-size:1.5rem;'>{icon}</div>
                <div class='metric-num'>{val}</div>
                <div class='metric-label'>{label}</div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Score over time
    df_sorted = df.sort_values("date")
    fig = px.line(
        df_sorted, x="date", y="score", color="category",
        title="Score History",
        labels={"score": "Score (%)", "date": "Date"},
        color_discrete_map={
            "General Knowledge": "#1a73e8",
            "Funny Riddles":     "#f9a825",
            "Simple Subject Knowledge": "#2e7d32",
        },
        markers=True,
    )
    fig.update_layout(
        plot_bgcolor="white",
        paper_bgcolor="white",
        font_family="Inter",
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig.update_yaxes(range=[0, 105])
    st.plotly_chart(fig, use_container_width=True)

    # Category breakdown
    col_pie, col_bar = st.columns(2)
    with col_pie:
        cat_avg = df.groupby("category")["score"].mean().reset_index()
        fig2 = px.pie(cat_avg, values="score", names="category", title="Avg Score by Category",
                      color_discrete_map={
                          "General Knowledge": "#1a73e8",
                          "Funny Riddles":     "#f9a825",
                          "Simple Subject Knowledge": "#2e7d32",
                      })
        fig2.update_layout(paper_bgcolor="white", font_family="Inter")
        st.plotly_chart(fig2, use_container_width=True)

    with col_bar:
        diff_avg = df.groupby("difficulty")["score"].mean().reset_index()
        fig3 = px.bar(diff_avg, x="difficulty", y="score", title="Avg Score by Difficulty",
                      color="difficulty",
                      color_discrete_map={"easy": "#00c853", "medium": "#ff6f00", "hard": "#d50000"})
        fig3.update_layout(paper_bgcolor="white", font_family="Inter", showlegend=False)
        st.plotly_chart(fig3, use_container_width=True)

    # History table
    st.markdown("### 📋 Quiz History")
    display_df = df[["date", "category", "difficulty", "score", "correct", "total"]].copy()
    display_df.columns = ["Date", "Category", "Difficulty", "Score (%)", "Correct", "Total"]
    st.dataframe(display_df, use_container_width=True, hide_index=True)

# ══════════════════════════════════════════════════════════════════════════════
# CERTIFICATE PAGE
# ══════════════════════════════════════════════════════════════════════════════
def page_certificate():
    if not st.session_state.user:
        goto("login")
        return

    u  = st.session_state.user
    df = get_user_scores(u["username"])

    st.markdown("## 🎓 Your Certificates")

    if df.empty:
        st.info("Complete a quiz to earn your first certificate!")
        if st.button("Take a Quiz →", use_container_width=True):
            goto("categories")
        return

    # Let user pick which quiz to generate certificate for
    best = df.sort_values("score", ascending=False).iloc[0]
    cats  = df["category"].unique().tolist()
    sel   = st.selectbox("Select Quiz Category", cats)
    cat_df = df[df["category"] == sel].sort_values("score", ascending=False).iloc[0]

    score = cat_df["score"]
    diff  = cat_df["difficulty"]

    st.markdown(f"""
    <div class='notif notif-info'>
        Generating certificate for <strong>{sel}</strong> — Score: <strong>{score:.0f}%</strong> ({diff.capitalize()})
    </div>
    """, unsafe_allow_html=True)

    cert_html = generate_certificate_html(u["name"], sel, score, diff)
    st.components.v1.html(cert_html, height=560, scrolling=False)

    st.download_button(
        label="⬇️ Download Certificate (HTML)",
        data=cert_html.encode("utf-8"),
        file_name=f"QuizWorld_Certificate_{u['name'].replace(' ','_')}.html",
        mime="text/html",
        use_container_width=True,
    )

# ══════════════════════════════════════════════════════════════════════════════
# ROUTER
# ══════════════════════════════════════════════════════════════════════════════
render_sidebar()

page = st.session_state.page
PAGE_MAP = {
    "home":        page_home,
    "login":       page_login,
    "signup":      page_signup,
    "categories":  page_categories,
    "quiz":        page_quiz,
    "result":      page_result,
    "leaderboard": page_leaderboard,
    "my_scores":   page_my_scores,
    "certificate": page_certificate,
}

renderer = PAGE_MAP.get(page, page_home)
renderer()
