import streamlit as st
import pandas as pd


def show_traceability_dashboard():

    st.title("🔗 Requirement Traceability Dashboard")

    st.markdown("""
    This dashboard shows the relationship between
    software requirements, design modules,
    and test cases.
    """)

    st.success(
        "Traceability Visualization Module"
    )

    st.divider()

    st.subheader(
        "Requirement Traceability Matrix"
    )

    traceability_data = pd.DataFrame(
        {
            "Requirement": [
                "User Login",
                "Password Reset",
                "Online Payment",
                "Email Notification",
                "Shipment Tracking"
            ],

            "Design Module": [
                "Authentication Service",
                "Password Module",
                "Payment Gateway",
                "Notification Service",
                "Tracking Service"
            ],

            "Test Case": [
                "TC_LOGIN_01",
                "TC_RESET_02",
                "TC_PAY_03",
                "TC_NOTIFY_04",
                "TC_TRACK_05"
            ],

            "Trace Status": [
                "Linked",
                "Linked",
                "Linked",
                "Linked",
                "Linked"
            ]
        }
    )

    st.dataframe(
        traceability_data,
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "Traceability Coverage"
    )

    coverage_data = pd.DataFrame(
        {
            "Category": [
                "Requirements",
                "Modules",
                "Test Cases"
            ],

            "Count": [
                5,
                5,
                5
            ]
        }
    )

    st.bar_chart(
        coverage_data.set_index(
            "Category"
        )
    )

    st.divider()

    st.subheader(
        "Requirement → Module Mapping"
    )

    mapping_df = pd.DataFrame(
        {
            "Requirement": [
                "Login",
                "Payment",
                "Notification",
                "Tracking"
            ],

            "Modules Linked": [
                1,
                1,
                1,
                1
            ]
        }
    )

    st.bar_chart(
        mapping_df.set_index(
            "Requirement"
        )
    )

    st.divider()

    st.subheader(
        "Current Traceability Status"
    )

    st.info(
        """
        ✅ Requirements Linked: 5

        ✅ Modules Linked: 5

        ✅ Test Cases Linked: 5

        ✅ Traceability Coverage: 100%
        """
    )

    st.divider()

    st.subheader(
        "Planned Integration"
    )

    st.warning(
        """
        This dashboard currently uses
        sample traceability data.

        Once the Traceability Engine
        (Person 1 module) is completed,
        the dashboard will automatically
        load mappings from trace_matrix.csv.
        """
    )