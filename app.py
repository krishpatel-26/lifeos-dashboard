# ============================================================
# LIFEOS – ADVANCED STREAMLIT DASHBOARD
# ============================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, date, timedelta
import random
import math

# ============================================================
# APP CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="LifeOS Dashboard",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# GLOBAL CONSTANTS
# ============================================================

HEADING_SIZE = "16px"
TEXT_SIZE = "12px"

PRIMARY_COLOR = "#6366f1"
SECONDARY_COLOR = "#8b5cf6"
DARK_TEXT = "#0f172a"
LIGHT_BG = "#f8fafc"

# ============================================================
# GLOBAL STYLES (TYPOGRAPHY + LAYOUT CONTROL)
# ============================================================

st.markdown(f"""
<style>

/* ---------------- BASE ---------------- */
.stApp {{
    background: linear-gradient(135deg, #eef2ff, {LIGHT_BG});
    font-family: Inter, system-ui, sans-serif;
}}

/* ---------------- TYPOGRAPHY ---------------- */
h1, h2, h3, h4 {{
    font-size: {HEADING_SIZE} !important;
    font-weight: 700;
    color: {DARK_TEXT};
}}

p, span, div, label {{
    font-size: {TEXT_SIZE} !important;
    color: #1e293b;
}}

/* ---------------- SIDEBAR ---------------- */
section[data-testid="stSidebar"] {{
    background: linear-gradient(180deg, #020617, #0f172a);
}}
section[data-testid="stSidebar"] * {{
    color: white !important;
    font-size: 12px !important;
}}

/* ---------------- CARD ---------------- */
.card {{
    background: rgba(255,255,255,0.8);
    backdrop-filter: blur(16px);
    border-radius: 18px;
    padding: 20px;
    margin-bottom: 20px;
    border: 1px solid rgba(255,255,255,0.4);
    box-shadow: 0 30px 80px rgba(0,0,0,0.12);
    transition: all 0.3s ease;
}}

.card:hover {{
    transform: translateY(-6px);
    box-shadow: 0 45px 120px rgba(0,0,0,0.18);
}}

/* ---------------- KPI ---------------- */
.kpi {{
    font-size: 28px !important;
    font-weight: 800;
    color: #020617;
}}

/* ---------------- BUTTON ---------------- */
.stButton > button {{
    background: linear-gradient(90deg, {PRIMARY_COLOR}, {SECONDARY_COLOR});
    color: white;
    font-weight: 700;
    border-radius: 14px;
    height: 40px;
    border: none;
    transition: all 0.25s ease;
}}

.stButton > button:hover {{
    transform: scale(1.05);
    box-shadow: 0 15px 40px rgba(99,102,241,0.5);
}}

/* ---------------- ANIMATION ---------------- */
@keyframes fadeUp {{
    from {{opacity: 0; transform: translateY(15px);}}
    to {{opacity: 1; transform: translateY(0);}}
}}

.block-container {{
    animation: fadeUp 0.6s ease;
}}

</style>
""", unsafe_allow_html=True)

# ============================================================
# SIDEBAR NAVIGATION
# ============================================================

st.sidebar.title("LifeOS")
st.sidebar.caption("Personal Intelligence Dashboard")

PAGE = st.sidebar.radio(
    "Navigate",
    ["Dashboard", "Habits", "Journal", "Analytics", "Settings"]
)

st.sidebar.markdown("---")
st.sidebar.caption("Advanced Streamlit Build\nOffline • Portfolio-grade")

# ============================================================
# DATA MODELS (SIMULATED BUT STRUCTURED)
# ============================================================

TODAY = date.today()

HABITS = {
    "Coding": random.randint(1, 3),
    "Exercise": random.randint(0, 1),
    "Reading": random.randint(0, 2),
    "Meditation": random.randint(0, 1),
    "Planning": random.randint(0, 1),
}

TIME_ALLOCATION = {
    "Deep Work": 4,
    "Meetings": 2,
    "Learning": 2,
    "Breaks": 1,
    "Distractions": 1,
}

FOCUS_SCORE = 78 + random.randint(-5, 5)
MOOD = random.choice(["🙂 Focused", "😊 Productive", "😐 Neutral"])

# ============================================================
# HELPER FUNCTIONS (UI BUILDERS)
# ============================================================

def card_start():
    st.markdown('<div class="card">', unsafe_allow_html=True)

def card_end():
    st.markdown('</div>', unsafe_allow_html=True)

def kpi(title, value):
    card_start()
    st.markdown(title)
    st.markdown(f"<div class='kpi'>{value}</div>", unsafe_allow_html=True)
    card_end()

# ============================================================
# DASHBOARD PAGE (PRIMARY PRODUCT)
# ============================================================

if PAGE == "Dashboard":

    # --------------------------------------------------------
    # HEADER
    # --------------------------------------------------------
    card_start()
    st.markdown("### 🌟 Daily Overview")
    st.write(TODAY.strftime("%A, %d %B %Y"))
    card_end()

    # --------------------------------------------------------
    # KPI ROW
    # --------------------------------------------------------
    c1, c2, c3, c4 = st.columns(4)

    with c1:
        kpi("Focus Score", f"{FOCUS_SCORE}%")

    with c2:
        kpi("Habits Logged", sum(HABITS.values()))

    with c3:
        kpi("Mood", MOOD)

    with c4:
        kpi("Productive Hours", "7h")

    # --------------------------------------------------------
    # CHARTS ROW
    # --------------------------------------------------------
    left, right = st.columns(2)

    # -------- HABITS PIE --------
    with left:
        card_start()
        st.markdown("### Habit Distribution")

        habit_df = pd.DataFrame({
            "Habit": HABITS.keys(),
            "Count": HABITS.values()
        })

        fig = px.pie(
            habit_df,
            names="Habit",
            values="Count",
            hole=0.35
        )

        fig.update_layout(
            margin=dict(t=0, b=0, l=0, r=0),
            font=dict(size=12)
        )

        st.plotly_chart(fig, use_container_width=True)
        card_end()

    # -------- TIME DONUT --------
    with right:
        card_start()
        st.markdown("### Time Allocation")

        time_df = pd.DataFrame({
            "Category": TIME_ALLOCATION.keys(),
            "Hours": TIME_ALLOCATION.values()
        })

        fig2 = px.pie(
            time_df,
            names="Category",
            values="Hours",
            hole=0.55
        )

        fig2.update_layout(
            margin=dict(t=0, b=0, l=0, r=0),
            font=dict(size=12)
        )

        st.plotly_chart(fig2, use_container_width=True)
        card_end()

    # --------------------------------------------------------
    # PROGRESS
    # --------------------------------------------------------
    card_start()
    st.markdown("### Daily Progress")

    progress_val = min(sum(HABITS.values()) / 10, 1.0)
    st.progress(progress_val)

    st.write("Consistency is improving. Keep momentum steady.")
    card_end()

    # --------------------------------------------------------
    # INSIGHTS
    # --------------------------------------------------------
    card_start()
    st.markdown("### Insights")

    st.write("• Highest focus observed between 10:00–13:00")
    st.write("• Coding sessions correlate strongly with focus score")
    st.write("• Short breaks increased sustained attention")
    card_end()

# ============================================================
# PLACEHOLDER PAGES (SECONDARY)
# ============================================================

elif PAGE == "Habits":
    st.info("Habits module under expansion")

elif PAGE == "Journal":
    st.info("Journal module under expansion")

elif PAGE == "Analytics":
    st.info("Analytics module under expansion")

elif PAGE == "Settings":
    st.info("Settings module under expansion")
