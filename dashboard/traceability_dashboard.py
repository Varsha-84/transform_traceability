import streamlit as st
import pandas as pd
import os


def show_traceability_dashboard():

    st.title("🔗 Requirement Traceability Dashboard")

    st.markdown("""
This dashboard displays automatically generated
requirement traceability links using a Transformer model.
""")

    st.success(
        "Transformer-Based Traceability Engine Active"
    )

    st.divider()

    csv_path = "outputs/trace_matrix.csv"

    try:

        traceability_data = pd.read_csv(
            csv_path
        )

    except Exception:

        st.error(
            "Traceability matrix not found. Run traceability_model.py first."
        )

        return

    st.subheader(
        "Requirement Traceability Matrix"
    )

    st.dataframe(
        traceability_data,
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "Traceability Coverage"
    )

    st.info("""
X-Axis : Traceability Components

Y-Axis : Number of Records

Purpose : Shows total requirements and design modules available in the traceability system.
""")

    total_requirements = len(
        traceability_data
    )

    total_modules = traceability_data[
        "Design Module"
    ].nunique()

    coverage_data = pd.DataFrame(
        {
            "Category": [
                "Requirements",
                "Design Modules"
            ],
            "Count": [
                total_requirements,
                total_modules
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

    st.info("""
X-Axis : Requirements

Y-Axis : Similarity Score

Purpose : Shows the strength of traceability links between requirements and design modules.
""")

    mapping_df = pd.DataFrame(
        {
            "Requirement":
                traceability_data[
                    "Requirement"
                ],
            "Similarity":
                traceability_data[
                    "Similarity"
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
        "Confidence Distribution"
    )

    st.info("""
X-Axis : Confidence Level

Y-Axis : Number of Traceability Links

Purpose : Shows the distribution of High, Medium and Low confidence links.
""")

    confidence_counts = (
        traceability_data[
            "Confidence"
        ].value_counts()
    )

    st.bar_chart(
        confidence_counts
    )

    st.divider()

    st.subheader(
        "Project Statistics"
    )

    high_confidence = len(
        traceability_data[
            traceability_data[
                "Confidence"
            ] == "High"
        ]
    )

    medium_confidence = len(
        traceability_data[
            traceability_data[
                "Confidence"
            ] == "Medium"
        ]
    )

    low_confidence = len(
        traceability_data[
            traceability_data[
                "Confidence"
            ] == "Low"
        ]
    )

    average_similarity = round(
        traceability_data[
            "Similarity"
        ].mean(),
        4
    )

    st.info(
        f"""
✅ Total Requirements: {total_requirements}

✅ Total Design Modules: {total_modules}

✅ Average Similarity Score: {average_similarity}

✅ High Confidence Links: {high_confidence}

✅ Medium Confidence Links: {medium_confidence}

✅ Low Confidence Links: {low_confidence}
"""
    )

    st.divider()

    # =========================
    # HISTORY MANAGEMENT
    # =========================

    st.subheader(
        "History Management"
    )

    trace_to_delete = (
        st.selectbox(
            "Select Trace Record",
            options=traceability_data.index,
            format_func=lambda x:
            f"{traceability_data.loc[x, 'Requirement']} ➜ "
            f"{traceability_data.loc[x, 'Design Module']}"
        )
    )

    if st.button(
        "Delete Selected Trace Record"
    ):

        updated_df = (
            traceability_data.drop(
                trace_to_delete
            )
        )

        updated_df.to_csv(
            csv_path,
            index=False
        )

        st.success(
            "Traceability record deleted successfully!"
        )

        st.rerun()

    if st.button(
        "🗑️ Clear All Traceability History"
    ):

        empty_df = pd.DataFrame(
            columns=traceability_data.columns
        )

        empty_df.to_csv(
            csv_path,
            index=False
        )

        st.success(
            "All traceability records deleted!"
        )

        st.rerun()

    st.divider()

    st.subheader(
        "Traceability History"
    )

    st.dataframe(
        traceability_data,
        use_container_width=True
    )

    st.divider()

    st.subheader(
        "System Status"
    )

    st.success(
        """
Traceability Engine: ACTIVE

Transformer Model: all-MiniLM-L6-v2

Similarity Method: Cosine Similarity

Trace Matrix Generation: SUCCESSFUL
"""
    )