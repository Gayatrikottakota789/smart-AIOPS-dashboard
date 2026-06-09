import streamlit as st
import requests
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd

BACKEND_URL = "http://localhost:8000/api"

st.set_page_config(page_title="Reconciliation Dashboard", page_icon="📊", layout="wide")

st.markdown("""
<style>
    .main { background: #111827; }
    .block-container { padding-top: 1.5rem; }
</style>
""", unsafe_allow_html=True)

st.markdown("# 📊 E-Commerce Reconciliation Dashboard")
st.markdown("Upload your Orders and Payments files — get instant mismatch analysis.")
st.markdown("---")

# File uploaders side by side
col_up1, col_up2 = st.columns(2)

with col_up1:
    orders_file = st.file_uploader(
        "🛒 Upload Orders File",
        type=["csv", "xlsx"],
        key="orders",
        help="Must have columns: order_id, amount, status, date"
    )
    if orders_file:
        st.success(f"✅ {orders_file.name}")

with col_up2:
    payments_file = st.file_uploader(
        "💳 Upload Payments File",
        type=["csv", "xlsx"],
        key="payments",
        help="Must have columns: order_id, amount, status, date"
    )
    if payments_file:
        st.success(f"✅ {payments_file.name}")

# Reconcile button
st.markdown("---")
if orders_file and payments_file:
    if st.button("🔄 Reconcile Now", type="primary", use_container_width=False):
        with st.spinner("⚙️ Matching orders with payments..."):
            try:
                response = requests.post(
                    f"{BACKEND_URL}/reconcile",
                    files={
                        "orders_file":   (orders_file.name,   orders_file.getvalue()),
                        "payments_file": (payments_file.name, payments_file.getvalue())
                    }
                )
                if response.status_code == 200:
                    st.session_state["recon_result"]        = response.json()
                    st.session_state["recon_orders_data"]   = orders_file.getvalue()
                    st.session_state["recon_orders_name"]   = orders_file.name
                    st.session_state["recon_payments_data"] = payments_file.getvalue()
                    st.session_state["recon_payments_name"] = payments_file.name
                    st.success("✅ Reconciliation complete!")
                else:
                    st.error(f"❌ Error: {response.text}")
            except Exception as e:
                st.error(f"❌ Backend connection failed: {e}")
else:
    st.info("👆 Please upload both Orders and Payments files to proceed.")

# Show results
if "recon_result" in st.session_state:
    result = st.session_state["recon_result"]
    st.markdown("---")

    # KPI Cards
    st.markdown("### 📊 Summary")
    c1, c2, c3, c4, c5, c6 = st.columns(6)
    c1.metric("📦 Total Orders",  result.get("total_orders", 0))
    c2.metric("✅ Matched",        result.get("matched", 0))
    c3.metric("⚠️ Mismatched",    result.get("mismatched", 0))
    c4.metric("❌ Unmatched",      result.get("unmatched", 0))
    c5.metric("📈 Match Rate",    f"{result.get('match_rate', 0)}%")
    c6.metric("💰 Total Gap ₹",   f"₹{result.get('total_gap_inr', 0):,.2f}")

    st.markdown("---")

    col_chart1, col_chart2 = st.columns(2)

    # Pie chart
    with col_chart1:
        st.markdown("### 🥧 Status Distribution")
        status_counts = result.get("status_counts", {})
        fig_pie = go.Figure(go.Pie(
            labels=list(status_counts.keys()),
            values=list(status_counts.values()),
            hole=0.45,
            marker_colors=["#22c55e", "#f59e0b", "#ef4444"]
        ))
        fig_pie.update_layout(
            plot_bgcolor="#0f2038", paper_bgcolor="#0f2038",
            font_color="#e2e8f0", height=320,
            margin=dict(t=20, b=20)
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    # Bar chart — top mismatches by gap
    with col_chart2:
        st.markdown("### 📊 Top Mismatches by ₹ Gap")
        mismatch_list = result.get("mismatch_list", [])
        if mismatch_list:
            df_m = pd.DataFrame(mismatch_list).sort_values("gap", ascending=False).head(10)
            fig_bar = go.Figure(go.Bar(
                x=df_m["order_id"].astype(str),
                y=df_m["gap"],
                marker_color="#f59e0b",
                text=df_m["gap"].round(2),
                textposition="auto"
            ))
            fig_bar.update_layout(
                plot_bgcolor="#0f2038", paper_bgcolor="#0f2038",
                font_color="#e2e8f0", height=320,
                xaxis_title="Order ID", yaxis_title="Gap (₹)",
                margin=dict(t=20, b=60)
            )
            st.plotly_chart(fig_bar, use_container_width=True)
        else:
            st.success("🎉 No mismatches found!")

    # Mismatch Table
    st.markdown("---")
    st.markdown("### 🔍 Mismatch Detail Table")

    mismatch_list = result.get("mismatch_list", [])
    if mismatch_list:
        df_display = pd.DataFrame(mismatch_list)

        # Filter
        status_filter = st.multiselect(
            "Filter by Status",
            options=["Mismatched", "Unmatched"],
            default=["Mismatched", "Unmatched"]
        )
        df_filtered = df_display[df_display["status"].isin(status_filter)]

        # Color rows
        def highlight_status(row):
            if row["status"] == "Unmatched":
                return ["background-color: #3b1515"] * len(row)
            elif row["status"] == "Mismatched":
                return ["background-color: #3b2e00"] * len(row)
            return [""] * len(row)

        st.dataframe(
            df_filtered.style.apply(highlight_status, axis=1),
            use_container_width=True,
            height=400
        )
        st.caption(f"Showing {len(df_filtered)} of {len(df_display)} problem records")
    else:
        st.success("🎉 All orders matched perfectly! No issues found.")

    # Export buttons
    st.markdown("---")
    st.markdown("### 📥 Export Reports")
    exp_col1, exp_col2 = st.columns(2)

    with exp_col1:
        if st.button("📄 Download PDF Report"):
            with st.spinner("Generating PDF..."):
                try:
                    pdf_resp = requests.post(
                        f"{BACKEND_URL}/export-recon-pdf",
                        files={
                            "orders_file":   (st.session_state["recon_orders_name"],   st.session_state["recon_orders_data"]),
                            "payments_file": (st.session_state["recon_payments_name"], st.session_state["recon_payments_data"])
                        }
                    )
                    if pdf_resp.status_code == 200:
                        st.download_button("⬇️ Save PDF", pdf_resp.content, "reconciliation_report.pdf", "application/pdf")
                    else:
                        st.error("PDF generation failed.")
                except Exception as e:
                    st.error(f"Error: {e}")

    with exp_col2:
        if st.button("📊 Download Excel Report"):
            with st.spinner("Generating Excel..."):
                try:
                    xl_resp = requests.post(
                        f"{BACKEND_URL}/export-recon-excel",
                        files={
                            "orders_file":   (st.session_state["recon_orders_name"],   st.session_state["recon_orders_data"]),
                            "payments_file": (st.session_state["recon_payments_name"], st.session_state["recon_payments_data"])
                        }
                    )
                    if xl_resp.status_code == 200:
                        st.download_button("⬇️ Save Excel", xl_resp.content, "reconciliation_report.xlsx",
                                           "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
                    else:
                        st.error("Excel generation failed.")
                except Exception as e:
                    st.error(f"Error: {e}")
