import streamlit as st
import requests
import plotly.graph_objects as go

BACKEND_URL = "http://localhost:8000/api"

st.set_page_config(page_title="AI Log Analyser", page_icon="🤖", layout="wide")

st.markdown("""
<style>
    .main { background: #111827; }
    .block-container { padding-top: 1.5rem; }
</style>
""", unsafe_allow_html=True)

st.markdown("# 🤖 AI Log Analyser")
st.markdown("Upload any log file — Groq AI will analyse it instantly.")
st.markdown("---")

# File uploader
uploaded_file = st.file_uploader(
    "📂 Upload your log file",
    type=["log", "txt", "csv"],
    help="Supports .log, .txt, .csv files"
)

if uploaded_file:
    st.success(f"✅ File uploaded: **{uploaded_file.name}** ({round(len(uploaded_file.getvalue())/1024, 2)} KB)")

    col_btn1, col_btn2 = st.columns([1, 5])
    analyse_clicked = col_btn1.button("🔍 Analyse", type="primary", use_container_width=True)

    if analyse_clicked:
        with st.spinner("🤖 Groq AI is analysing your log file..."):
            try:
                response = requests.post(
                    f"{BACKEND_URL}/analyse-log",
                    files={"file": (uploaded_file.name, uploaded_file.getvalue())}
                )
                if response.status_code == 200:
                    result = response.json()
                    st.session_state["log_result"]   = result
                    st.session_state["log_file_data"] = uploaded_file.getvalue()
                    st.session_state["log_filename"]  = uploaded_file.name
                    st.success("✅ Analysis complete!")
                else:
                    st.error(f"❌ Error: {response.text}")
            except Exception as e:
                st.error(f"❌ Could not connect to backend: {e}")

# Show results
if "log_result" in st.session_state:
    result = st.session_state["log_result"]
    st.markdown("---")

    # Severity color
    sev_color = {"LOW": "🟢", "MEDIUM": "🟡", "HIGH": "🟠", "CRITICAL": "🔴"}
    sev_icon  = sev_color.get(result.get("severity", "LOW"), "🟢")

    # KPI cards
    st.markdown("### 📊 Analysis Summary")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("🔴 Errors",    result.get("error_count", 0))
    c2.metric("🟡 Warnings",  result.get("warning_count", 0))
    c3.metric("⚠️ Severity",  result.get("severity", "LOW"))
    c4.metric("📄 File",      result.get("filename", "N/A"))

    st.markdown("---")

    # AI Summary
    col_left, col_right = st.columns([3, 2])

    with col_left:
        st.markdown("### 💬 AI Summary")
        st.info(result.get("summary", "No summary available."))

        st.markdown("### 🔍 Root Cause")
        st.warning(result.get("root_cause", "No root cause identified."))

        st.markdown("### ✅ Recommended Actions")
        for i, s in enumerate(result.get("suggestions", []), 1):
            st.markdown(f"**{i}.** {s.strip()}")

        # Top errors
        top_errors = result.get("top_errors", [])
        if top_errors and top_errors[0].lower() != "none":
            st.markdown("### 🔥 Top Errors Detected")
            for err in top_errors:
                if err.strip():
                    st.error(f"• {err.strip()}")

    with col_right:
        # Chart
        st.markdown("### 📈 Severity Breakdown")
        labels = ["Errors", "Warnings", "Others"]
        values = [
            result.get("error_count", 0),
            result.get("warning_count", 0),
            max(0, 5 - result.get("error_count", 0) - result.get("warning_count", 0))
        ]
        colors = ["#ef4444", "#f59e0b", "#6366f1"]
        fig = go.Figure(go.Bar(
            x=labels, y=values,
            marker_color=colors,
            text=values, textposition="auto"
        ))
        fig.update_layout(
            plot_bgcolor="#0f2038",
            paper_bgcolor="#0f2038",
            font_color="#e2e8f0",
            height=300,
            margin=dict(t=20, b=20)
        )
        st.plotly_chart(fig, use_container_width=True)

    # Log preview
    st.markdown("---")
    st.markdown("### 📄 Log Preview")
    preview = result.get("raw_log_preview", "")
    st.code(preview if preview else "No preview available.", language="text")

    # PDF Download
    st.markdown("---")
    st.markdown("### 📥 Export Report")
    if st.button("📄 Download PDF Report", type="secondary"):
        with st.spinner("Generating PDF..."):
            try:
                pdf_response = requests.post(
                    f"{BACKEND_URL}/export-log-pdf",
                    files={"file": (
                        st.session_state["log_filename"],
                        st.session_state["log_file_data"]
                    )}
                )
                if pdf_response.status_code == 200:
                    st.download_button(
                        label="⬇️ Click to Save PDF",
                        data=pdf_response.content,
                        file_name="log_analysis_report.pdf",
                        mime="application/pdf"
                    )
                else:
                    st.error("PDF generation failed.")
            except Exception as e:
                st.error(f"Error: {e}")
else:
    if not uploaded_file:
        st.markdown("""
        <div style='background:#0f2038;border:1px dashed rgba(99,102,241,0.4);
                    border-radius:12px;padding:40px;text-align:center;'>
            <h3 style='color:#94a3b8;'>📂 Upload a log file to get started</h3>
            <p style='color:#475569;'>Supported: .log · .txt · .csv</p>
        </div>
        """, unsafe_allow_html=True)
