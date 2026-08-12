import streamlit as st

from utils.export import (
    dataframe_to_csv,
    dataframe_to_excel,
    statistics_to_csv,
    insights_to_txt
)

from utils.statistics import (
    get_descriptive_statistics
)

from utils.insights import (
    generate_all_insights
)


# =========================================================
# Page Configuration
# =========================================================

st.set_page_config(
    page_title="Export | Smart Data Analyzer",
    page_icon="📄",
    layout="wide"
)


# =========================================================
# Dataset Check
# =========================================================

if "cleaned_df" not in st.session_state:

    st.warning(
        "⚠️ Please upload a dataset before exporting."
    )

    st.stop()


df = st.session_state.cleaned_df


# =========================================================
# Header
# =========================================================

st.title("📄 Export & Reports")

st.markdown(
    """
    Download your cleaned dataset, statistical analysis,
    and automatically generated business insights.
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
        "Duplicate Rows",
        f"{df.duplicated().sum():,}"
    )


st.divider()


# =========================================================
# Cleaned Dataset
# =========================================================

st.subheader("📥 Download Cleaned Dataset")

st.write(
    "Download the currently cleaned dataset."
)

csv_data = dataframe_to_csv(df)

excel_data = dataframe_to_excel(df)


col1, col2 = st.columns(2)

with col1:

    st.download_button(
        label="⬇️ Download Cleaned CSV",
        data=csv_data,
        file_name="cleaned_dataset.csv",
        mime="text/csv",
        use_container_width=True
    )

with col2:

    st.download_button(
        label="📊 Download Cleaned Excel",
        data=excel_data,
        file_name="cleaned_dataset.xlsx",
        mime=(
            "application/"
            "vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        ),
        use_container_width=True
    )


st.divider()


# =========================================================
# Statistics Export
# =========================================================

st.subheader("📈 Export Statistical Analysis")

statistics_df = get_descriptive_statistics(df)

if not statistics_df.empty:

    st.dataframe(
        statistics_df,
        use_container_width=True,
        hide_index=True
    )

    statistics_data = statistics_to_csv(
        statistics_df
    )

    st.download_button(
        label="⬇️ Download Statistics CSV",
        data=statistics_data,
        file_name="statistical_analysis.csv",
        mime="text/csv",
        use_container_width=True
    )

else:

    st.info(
        "No numerical columns are available "
        "for statistical analysis."
    )


st.divider()


# =========================================================
# Business Insights
# =========================================================

st.subheader("💡 Export Business Insights")

insights = generate_all_insights(df)

if insights:

    for insight in insights:

        st.markdown(
            f"- {insight}"
        )

    insights_data = insights_to_txt(
        insights
    )

    st.download_button(
        label="⬇️ Download Insights",
        data=insights_data,
        file_name="business_insights.txt",
        mime="text/plain",
        use_container_width=True
    )

else:

    st.info(
        "No insights are currently available."
    )


st.divider()


# =========================================================
# Complete Report
# =========================================================

st.subheader("📋 Analysis Report")

st.markdown(
    """
    The complete report will combine:

    - Dataset information
    - Statistical analysis
    - Data quality information
    - Business insights
    """
)

if st.button(
    "📄 Generate Report",
    use_container_width=True
):

    st.success(
        "Report preparation started."
    )

    st.info(
        "PDF report generation will be added "
        "in the next export enhancement."
    )