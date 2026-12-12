import streamlit as st
from models.impact_prediction import ChangeImpactPredictor


def show_impact_dashboard():

    st.title("🔍 Change Impact Prediction Dashboard")

    st.markdown("""
    This dashboard predicts the impact of requirement changes
    using Transformer-based semantic similarity.
    """)

    predictor = ChangeImpactPredictor()

    old_requirement = st.text_area(
        "Old Requirement",
        height=120,
        placeholder="Enter original requirement..."
    )

    new_requirement = st.text_area(
        "New Requirement",
        height=120,
        placeholder="Enter modified requirement..."
    )

    if st.button("Predict Impact"):

        if not old_requirement or not new_requirement:

            st.warning(
                "Please enter both requirements."
            )

            return

        with st.spinner("Analyzing Requirement Change..."):

            report = predictor.generate_report(
                old_requirement,
                new_requirement
            )

        st.success(
            "Impact Analysis Complete"
        )

        st.divider()

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Similarity",
                report["Similarity"]
            )

        with col2:
            st.metric(
                "Impact Score",
                f"{report['Impact Score']}%"
            )

        with col3:
            st.metric(
                "Risk Level",
                report["Risk Level"]
            )

        st.divider()

        st.subheader("Severity")

        severity = report["Severity"]

        if severity == "LOW":
            st.success(severity)

        elif severity == "MEDIUM":
            st.warning(severity)

        else:
            st.error(severity)

        st.divider()

        st.subheader(
            "Affected Artifacts"
        )

        artifacts = report[
            "Affected Artifacts"
        ]

        if artifacts:

            for artifact in artifacts.split(","):
                st.write(
                    f"✅ {artifact.strip()}"
                )

        else:

            st.info(
                "No affected artifacts found."
            )

        st.divider()

        st.subheader(
            "Related Requirements"
        )

        st.write(
            report[
                "Related Requirements"
            ]
        )

        st.divider()

        st.subheader(
            "Explanation"
        )

        st.info(
            report[
                "Explanation"
            ]
        )

        st.divider()

        st.subheader(
            "Generated Report"
        )

        st.json(report)