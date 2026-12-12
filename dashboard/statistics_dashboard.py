import streamlit as st
import pandas as pd
import os


def show_statistics_dashboard():

    st.title("📊 Change Impact Analytics Dashboard")

    csv_path = "outputs/impact_report.csv"

    if not os.path.exists(csv_path):

        st.error(
            "impact_report.csv not found!"
        )

        return

    df = pd.read_csv(csv_path)

    if df.empty:

        st.warning(
            "No reports available."
        )

        return

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Reports",
        len(df)
    )

    col2.metric(
        "Average Impact",
        round(
            df["Impact Score"].mean(),
            2
        )
    )

    col3.metric(
        "Highest Impact",
        round(
            df["Impact Score"].max(),
            2
        )
    )

    st.divider()

    # Impact Score Chart

    st.subheader(
        "Impact Score Analysis"
    )

    st.info("""
X-Axis : Requirements

Y-Axis : Impact Score (%)

Purpose : Shows how much each requirement change affects the system.
""")

    impact_chart = df[
        [
            "Old Requirement",
            "Impact Score"
        ]
    ].copy()

    impact_chart = (
        impact_chart.set_index(
            "Old Requirement"
        )
    )

    st.bar_chart(
        impact_chart
    )

    st.divider()

    # Impact Trend

    st.subheader(
        "Impact Trend"
    )

    st.info("""
X-Axis : Report Number

Y-Axis : Impact Score (%)

Purpose : Displays how impact values vary across generated reports.
""")

    trend_chart = df[
        ["Impact Score"]
    ]

    st.line_chart(
        trend_chart
    )

    st.divider()

    # Severity Distribution

    st.subheader(
        "Severity Distribution"
    )

    st.info("""
X-Axis : Severity Level

Y-Axis : Number of Requirement Changes

Purpose : Shows the count of LOW, MEDIUM, HIGH and CRITICAL changes.
""")

    severity_counts = (
        df["Severity"]
        .value_counts()
        .reset_index()
    )

    severity_counts.columns = [
        "Severity",
        "Count"
    ]

    st.bar_chart(
        severity_counts.set_index(
            "Severity"
        )
    )

    st.divider()

    # Risk Distribution

    st.subheader(
        "Risk Distribution"
    )

    st.info("""
X-Axis : Risk Category

Y-Axis : Number of Reports

Purpose : Shows the distribution of risk levels.
""")

    risk_counts = (
        df["Risk Level"]
        .value_counts()
        .reset_index()
    )

    risk_counts.columns = [
        "Risk Level",
        "Count"
    ]

    st.bar_chart(
        risk_counts.set_index(
            "Risk Level"
        )
    )

    st.divider()

    # Traceability Statistics

    st.subheader(
        "Traceability Statistics"
    )

    try:

        trace_df = pd.read_csv(
            "outputs/trace_matrix.csv"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Requirements",
            len(trace_df)
        )

        col2.metric(
            "Average Similarity",
            round(
                trace_df[
                    "Similarity"
                ].mean(),
                4
            )
        )

        col3.metric(
            "High Confidence Links",
            len(
                trace_df[
                    trace_df[
                        "Confidence"
                    ] == "High"
                ]
            )
        )

        st.info("""
X-Axis : Confidence Level

Y-Axis : Number of Traceability Links

Purpose : Shows confidence distribution of generated traceability links.
""")

        st.bar_chart(
            trace_df[
                "Confidence"
            ].value_counts()
        )

    except Exception:

        st.warning(
            "Traceability statistics unavailable."
        )

    st.divider()

    st.subheader(
        "History Management"
    )

    report_to_delete = (
        st.selectbox(
            "Select Report to Delete",
            options=df.index,
            format_func=lambda x:
            f"{df.loc[x, 'Old Requirement']} ➜ "
            f"{df.loc[x, 'New Requirement']}"
        )
    )

    if st.button(
        "Delete Selected Report"
    ):

        updated_df = (
            df.drop(
                report_to_delete
            )
        )

        updated_df.to_csv(
            csv_path,
            index=False
        )

        st.success(
            "Report deleted successfully!"
        )

        st.rerun()

    if st.button(
        "🗑️ Clear All History"
    ):

        empty_df = pd.DataFrame(
            columns=df.columns
        )

        empty_df.to_csv(
            csv_path,
            index=False
        )

        st.success(
            "All history deleted!"
        )

        st.rerun()

    st.divider()

    st.subheader(
        "Complete Report History"
    )

    st.dataframe(
        df,
        use_container_width=True
    )