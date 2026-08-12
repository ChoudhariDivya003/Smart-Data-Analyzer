import streamlit as st

from utils.insights import generate_all_insights


# =========================================================
# Page Configuration
# =========================================================

st.set_page_config(
    page_title="Insights | Smart Data Analyzer",
    page_icon="💡",
    layout="wide"
)


# =========================================================
# Dataset Check
# =========================================================

if "cleaned_df" not in st.session_state:

    st.warning(
        "⚠️ Please upload a dataset before generating insights."
    )

    st.stop()


df = st.session_state.cleaned_df


# =========================================================
# Header
# =========================================================

st.title("💡 Business Insights")

st.markdown(
    """
    Automatically discover useful patterns, data-quality issues,
    relationships, and statistical observations from your dataset.
    """
)


# =========================================================
# Dataset Summary
# =========================================================

st.subheader("📊 Dataset Summary")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Rows",
        f"{df.shape[0]:,}"
    )

with col2:
    st.metric(
        "Columns",
        df.shape[1]
    )

with col3:
    st.metric(
        "Missing Values",
        f"{df.isnull().sum().sum():,}"
    )

with col4:
    st.metric(
        "Duplicates",
        f"{df.duplicated().sum():,}"
    )


st.divider()


# =========================================================
# Generate Insights
# =========================================================

st.subheader("🧠 Automated Analysis")

if st.button(
    "✨ Generate Business Insights",
    use_container_width=True
):

    with st.spinner(
        "Analyzing your dataset..."
    ):

        insights = generate_all_insights(df)

    if insights:

        st.success(
            f"Generated {len(insights)} insights."
        )

        st.divider()

        for index, insight in enumerate(
            insights,
            start=1
        ):

            st.markdown(
                f"### {index}. {insight}"
            )

    else:

        st.info(
            "No significant insights could be generated "
            "from this dataset."
        )


# =========================================================
# Dataset Preview
# =========================================================

st.divider()

st.subheader("📄 Dataset Preview")

st.dataframe(
    df.head(20),
    use_container_width=True,
    hide_index=True
)