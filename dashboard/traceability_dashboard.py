import streamlit as st
import pandas as pd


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

    try:

        traceability_data = pd.read_csv(
            "outputs/trace_matrix.csv"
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