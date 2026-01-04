import streamlit as st

# Import dashboards
from dashboards.public import render_public_dashboard
from dashboards.shopkeeper import render_shopkeeper_panel
from dashboards.authority import render_authority_dashboard

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="EssentialWatch",
    layout="wide"
)

# ---------- SIDEBAR ----------
st.sidebar.markdown("## 🛡️ EssentialWatch")
st.sidebar.caption("Inventory Intelligence Platform")

st.sidebar.info(
    "⚠️ **Prototype Demo**\n\n"
    "Role-based access is implemented at the application level for demonstration purposes."
)

st.sidebar.markdown("### Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "🌍 Public Dashboard",
        "🏪 Shopkeeper Panel",
        "🏛 Authority Insights"
    ]
)

# ---------- ROUTING ----------
if page == "🌍 Public Dashboard":
    render_public_dashboard()

elif page == "🏪 Shopkeeper Panel":
    render_shopkeeper_panel()

elif page == "🏛 Authority Insights":
    render_authority_dashboard()
