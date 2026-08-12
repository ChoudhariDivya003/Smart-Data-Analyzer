import streamlit as st

from utils.statistics import (
    get_dataset_summary,
    get_descriptive_statistics,
    get_missing_value_statistics,
    get_unique_value_statistics,
    get_numeric_columns,
    get_categorical_columns,
    get_correlation_matrix,
    get_value_counts
)


# =========================================================
# Page Configuration
# =========================================================

st.set_page_config(
    page_title="Statistics | Smart Data Analyzer",
    page_icon="📊",
    layout="wide"
)


# =========================================================
# Dataset Check
# =========================================================

if "cleaned_df" not in st.session_state:

    st.warning(
        "⚠️ Please upload a dataset before opening Statistics."
    )

    st.stop()


df = st.session_state.cleaned_df


# =========================================================
# Page Header
# =========================================================

st.title("📊 Statistical Analysis")

st.markdown(
    "Explore descriptive statistics, missing values, "
    "unique values, and correlations in your dataset."
)


# =========================================================
# Dataset Summary
# =========================================================

summary = get_dataset_summary(df)

st.subheader("📌 Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Rows",
        f"{summary['Rows']:,}"
    )

with col2:
    st.metric(
        "Total Columns",
        summary["Columns"]
    )

with col3:
    st.metric(
        "Numeric Columns",
        summary["Numeric Columns"]
    )

with col4:
    st.metric(
        "Categorical Columns",
        summary["Categorical Columns"]
    )


col5, col6 = st.columns(2)

with col5:
    st.metric(
        "Missing Values",
        f"{summary['Missing Values']:,}"
    )

with col6:
    st.metric(
        "Duplicate Rows",
        f"{summary['Duplicate Rows']:,}"
    )


st.divider()


# =========================================================
# Descriptive Statistics
# =========================================================

st.subheader("📈 Descriptive Statistics")

descriptive_df = get_descriptive_statistics(df)

if not descriptive_df.empty:

    st.dataframe(
        descriptive_df,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "No numerical columns available for statistical analysis."
    )


st.divider()


# =========================================================
# Missing Value Analysis
# =========================================================

st.subheader("🔍 Missing Value Analysis")

missing_df = get_missing_value_statistics(df)

st.dataframe(
    missing_df,
    use_container_width=True,
    hide_index=True
)


st.divider()


# =========================================================
# Unique Value Analysis
# =========================================================

st.subheader("🔢 Unique Value Analysis")

unique_df = get_unique_value_statistics(df)

st.dataframe(
    unique_df,
    use_container_width=True,
    hide_index=True
)


st.divider()


# =========================================================
# Correlation Analysis
# =========================================================

st.subheader("🔗 Correlation Analysis")

correlation_df = get_correlation_matrix(df)

if not correlation_df.empty:

    st.dataframe(
        correlation_df,
        use_container_width=True
    )

    st.caption(
        "Values closer to +1 indicate a strong positive "
        "relationship, while values closer to -1 indicate "
        "a strong negative relationship."
    )

else:

    st.info(
        "At least two numerical columns are required "
        "for correlation analysis."
    )


st.divider()


# =========================================================
# Column Analysis
# =========================================================

st.subheader("🔎 Column Analysis")

all_columns = list(df.columns)

if all_columns:

    selected_column = st.selectbox(
        "Select a column",
        all_columns
    )

    value_count_df = get_value_counts(
        df,
        selected_column
    )

    st.write(
        f"### Value Distribution: `{selected_column}`"
    )

    st.dataframe(
        value_count_df,
        use_container_width=True,
        hide_index=True
    )