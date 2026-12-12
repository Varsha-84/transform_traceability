import streamlit as st

from dashboard.impact_dashboard import (
    show_impact_dashboard
)

from dashboard.statistics_dashboard import (
    show_statistics_dashboard
)

from dashboard.traceability_dashboard import (
    show_traceability_dashboard
)

st.set_page_config(
    page_title="Requirement Traceability System",
    page_icon="📊",
    layout="wide"
)

st.sidebar.title("📂 Navigation")

page = st.sidebar.radio(
    "Select Dashboard",
    [
        "Impact Dashboard",
        "Statistics Dashboard",
        "Traceability Dashboard"
    ]
)

if page == "Impact Dashboard":
    show_impact_dashboard()

elif page == "Statistics Dashboard":
    show_statistics_dashboard()

elif page == "Traceability Dashboard":
    show_traceability_dashboard()