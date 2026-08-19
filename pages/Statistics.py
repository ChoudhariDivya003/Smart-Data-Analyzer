import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from utils.statistics import (
    get_dataset_summary,
    get_descriptive_statistics,
    get_missing_value_statistics,
    get_unique_value_statistics,
    get_correlation_matrix,
    get_value_counts
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Statistics | Smart Data Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# LOAD CSS
# =========================================================

try:
    with open("styles/style.css", encoding="utf-8") as css:
        st.markdown(
            f"<style>{css.read()}</style>",
            unsafe_allow_html=True
        )
except FileNotFoundError:
    pass


# =========================================================
# DATASET CHECK
# =========================================================

if "cleaned_df" not in st.session_state:

    st.title("📊 Statistical Analysis")

    st.warning(
        "⚠️ Please upload a dataset before opening Statistics."
    )

    if st.button(
        "📂 Go to Upload",
        use_container_width=True
    ):
        st.switch_page("pages/Upload.py")

    st.stop()


# =========================================================
# GET DATASET
# =========================================================

df = st.session_state.cleaned_df.copy()


# =========================================================
# PAGE HEADER
# =========================================================

st.title("📊 Statistical Analysis")

st.markdown(
    """
    Explore your dataset using descriptive statistics,
    data-quality analysis, correlations and value distributions.
    """
)

st.divider()


# =========================================================
# DATASET OVERVIEW
# =========================================================

st.subheader("📌 Dataset Overview")

try:

    summary = get_dataset_summary(df)

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "Total Rows",
            f"{summary['Rows']:,}"
        )

    with col2:
        st.metric(
            "Total Columns",
            f"{summary['Columns']:,}"
        )

    with col3:
        st.metric(
            "Numeric Columns",
            f"{summary['Numeric Columns']:,}"
        )

    with col4:
        st.metric(
            "Categorical Columns",
            f"{summary['Categorical Columns']:,}"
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

except Exception as e:

    st.error(
        f"Unable to calculate dataset summary: {e}"
    )


st.divider()


# =========================================================
# DESCRIPTIVE STATISTICS
# =========================================================

st.subheader("📈 Descriptive Statistics")

try:

    descriptive_df = get_descriptive_statistics(df)

    if not descriptive_df.empty:

        st.dataframe(
            descriptive_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "ℹ️ No numerical columns are available "
            "for descriptive statistics."
        )

except Exception as e:

    st.error(
        f"Unable to calculate descriptive statistics: {e}"
    )


st.divider()


# =========================================================
# MISSING VALUE ANALYSIS
# =========================================================

st.subheader("🔍 Missing Value Analysis")

try:

    missing_df = get_missing_value_statistics(df)

    if not missing_df.empty:

        st.dataframe(
            missing_df,
            use_container_width=True,
            hide_index=True
        )

        # -------------------------------------------------
        # Missing Value Chart
        # -------------------------------------------------

        if "Missing Values" in missing_df.columns:

            chart_df = missing_df[
                missing_df["Missing Values"] > 0
            ].copy()

            if not chart_df.empty:

                st.markdown(
                    "#### 📊 Missing Values by Column"
                )

                fig = px.bar(
                    chart_df,
                    x="Column",
                    y="Missing Values",
                    title="Missing Values by Column",
                    text="Missing Values"
                )

                fig.update_layout(
                    height=450,
                    xaxis_title="Column",
                    yaxis_title="Missing Values"
                )

                fig.update_traces(
                    textposition="outside"
                )

                st.plotly_chart(
                    fig,
                    use_container_width=True
                )

            else:

                st.success(
                    "✅ No missing values found in the dataset."
                )

except Exception as e:

    st.error(
        f"Unable to analyze missing values: {e}"
    )


st.divider()


# =========================================================
# UNIQUE VALUE ANALYSIS
# =========================================================

st.subheader("🔢 Unique Value Analysis")

try:

    unique_df = get_unique_value_statistics(df)

    if not unique_df.empty:

        st.dataframe(
            unique_df,
            use_container_width=True,
            hide_index=True
        )

    else:

        st.info(
            "No unique-value information is available."
        )

except Exception as e:

    st.error(
        f"Unable to calculate unique values: {e}"
    )


st.divider()


# =========================================================
# CORRELATION ANALYSIS
# =========================================================

st.subheader("🔗 Correlation Analysis")

try:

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

        # -------------------------------------------------
        # Correlation Heatmap
        # -------------------------------------------------

        st.markdown(
            "#### 🌡️ Correlation Heatmap"
        )

        fig = go.Figure(
            data=go.Heatmap(
                z=correlation_df.values,
                x=correlation_df.columns,
                y=correlation_df.index,
                colorscale="RdBu",
                zmin=-1,
                zmax=1,
                text=correlation_df.round(2).values,
                texttemplate="%{text}",
                hovertemplate=(
                    "%{y} ↔ %{x}"
                    "<br>Correlation: %{z:.2f}"
                    "<extra></extra>"
                )
            )
        )

        fig.update_layout(
            height=600,
            xaxis_title="Features",
            yaxis_title="Features"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

    else:

        st.info(
            "ℹ️ At least two numerical columns are required "
            "for correlation analysis."
        )

except Exception as e:

    st.error(
        f"Unable to calculate correlation: {e}"
    )


st.divider()


# =========================================================
# COLUMN ANALYSIS
# =========================================================

st.subheader("🔎 Column Analysis")

all_columns = list(df.columns)

if all_columns:

    selected_column = st.selectbox(
        "Select a column to analyze",
        all_columns
    )

    try:

        value_count_df = get_value_counts(
            df,
            selected_column
        )

        st.markdown(
            f"### 📊 Value Distribution: `{selected_column}`"
        )

        if not value_count_df.empty:

            st.dataframe(
                value_count_df,
                use_container_width=True,
                hide_index=True
            )

            # -------------------------------------------------
            # Value Distribution Chart
            # -------------------------------------------------

            if len(value_count_df) <= 30:

                value_columns = value_count_df.columns.tolist()

                if len(value_columns) >= 2:

                    category_column = value_columns[0]
                    count_column = value_columns[-1]

                    fig = px.bar(
                        value_count_df,
                        x=category_column,
                        y=count_column,
                        title=f"Value Distribution — {selected_column}",
                        text=count_column
                    )

                    fig.update_layout(
                        height=450,
                        xaxis_title=selected_column,
                        yaxis_title="Count"
                    )

                    fig.update_traces(
                        textposition="outside"
                    )

                    st.plotly_chart(
                        fig,
                        use_container_width=True
                    )

            else:

                st.info(
                    "The column contains many unique values. "
                    "Showing the distribution table only."
                )

        else:

            st.info(
                "No value distribution data available "
                "for this column."
            )

    except Exception as e:

        st.error(
            f"Unable to analyze this column: {e}"
        )


st.divider()


# =========================================================
# DATASET PREVIEW
# =========================================================

st.subheader("📄 Dataset Preview")

st.dataframe(
    df.head(10),
    use_container_width=True,
    hide_index=True
)


st.divider()


# =========================================================
# QUICK NAVIGATION
# =========================================================

st.subheader("⚡ Quick Navigation")

col1, col2, col3, col4 = st.columns(4)

with col1:

    if st.button(
        "🧹 Cleaning",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Cleaning.py"
        )


with col2:

    if st.button(
        "📊 Dashboard",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Dashboard.py"
        )


with col3:

    if st.button(
        "📈 Visualization",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Visualization.py"
        )


with col4:

    if st.button(
        "💡 Insights",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Insights.py"
        )


st.divider()


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div style="
        text-align:center;
        padding:20px;
        opacity:0.7;
    ">

        📊 <b>Smart Data Analyzer</b>

        <br>

        <span style="font-size:13px;">
            Analyze • Visualize • Understand
        </span>

    </div>
    """,
    unsafe_allow_html=True
)