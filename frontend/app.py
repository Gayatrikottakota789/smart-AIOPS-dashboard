import streamlit as st

st.set_page_config(
    page_title="SmartOps AI Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    [data-testid="stSidebar"] { background: #0f2038; }
    [data-testid="stSidebar"] * { color: #e2e8f0 !important; }
    .main { background: #111827; }
    .block-container { padding-top: 2rem; }
    .metric-card {
        background: #0f2038;
        border: 1px solid rgba(99,102,241,0.3);
        border-radius: 12px;
        padding: 20px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("## ⚡ SmartOps AI")
    st.markdown("---")
    st.markdown("### 📌 Navigation")
    st.page_link("app.py",                        label="🏠 Home",                   icon=None)
    st.page_link("pages/1_Log_Analyser.py",       label="🤖 AI Log Analyser",        icon=None)
    st.page_link("pages/2_Reconciliation.py",     label="📊 Reconciliation Dashboard", icon=None)
    st.markdown("---")
    st.markdown("**Stack**")
    st.markdown("🐍 Python · FastAPI · Streamlit")
    st.markdown("🤖 Groq AI (LLaMA 3)")
    st.markdown("📊 Pandas · Plotly · fpdf2")

# Home Page
st.markdown("# ⚡ SmartOps AI Dashboard")
st.markdown("### AI-powered Operations Intelligence for E-Commerce Teams")
st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    st.markdown("""
    <div style='background:#0f2038;border:1px solid rgba(99,102,241,0.4);border-radius:14px;padding:28px;'>
        <h3 style='color:#a5b4fc;'>🤖 AI Log Analyser</h3>
        <p style='color:#94a3b8;'>Upload any log file (.log, .txt, .csv) and get instant AI-powered analysis.</p>
        <ul style='color:#cbd5e1;'>
            <li>Groq LLaMA 3 reads your log</li>
            <li>Finds errors, warnings, patterns</li>
            <li>Explains root cause in plain English</li>
            <li>Gives actionable fix suggestions</li>
            <li>Export as PDF report</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style='background:#0f2038;border:1px solid rgba(249,115,22,0.4);border-radius:14px;padding:28px;'>
        <h3 style='color:#fdba74;'>📊 Reconciliation Dashboard</h3>
        <p style='color:#94a3b8;'>Upload Orders + Payments and instantly find every mismatch.</p>
        <ul style='color:#cbd5e1;'>
            <li>Auto-matches on order_id</li>
            <li>Flags: Matched / Mismatched / Unmatched</li>
            <li>Shows total ₹ gap</li>
            <li>Interactive charts & filterable table</li>
            <li>Export as PDF or Excel</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.markdown("#### 🚀 Quick Start")
st.info("👈 Use the sidebar to navigate to either module. Upload your files and get instant results!")

col3, col4, col5, col6 = st.columns(4)
col3.metric("🤖 AI Model",    "Groq LLaMA 3")
col4.metric("⚡ Backend",     "FastAPI")
col5.metric("🖥️ Frontend",   "Streamlit")
col6.metric("📊 Data Engine", "Pandas")
