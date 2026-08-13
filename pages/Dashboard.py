import streamlit as st
import pandas as pd
import plotly.express as px


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Dashboard | Smart Data Analyzer",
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
# CHECK DATASET
# =========================================================

if "cleaned_df" not in st.session_state:

    st.title("📊 Data Dashboard")

    st.info(
        "👋 No dataset is currently loaded. "
        "Please upload a CSV or Excel file first."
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

df = st.session_state.cleaned_df


# =========================================================
# HEADER
# =========================================================

st.title("📊 Data Dashboard")

st.markdown(
    """
    <p style="font-size:17px;">
        Get a quick overview of your dataset and its current quality.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# =========================================================
# DATASET OVERVIEW
# =========================================================

st.subheader("📌 Dataset Overview")

col1, col2, col3, col4 = st.columns(4)


with col1:

    st.metric(
        label="Total Rows",
        value=f"{df.shape[0]:,}"
    )


with col2:

    st.metric(
        label="Total Columns",
        value=f"{df.shape[1]:,}"
    )


with col3:

    missing_values = int(
        df.isnull().sum().sum()
    )

    st.metric(
        label="Missing Values",
        value=f"{missing_values:,}"
    )


with col4:

    duplicate_rows = int(
        df.duplicated().sum()
    )

    st.metric(
        label="Duplicate Rows",
        value=f"{duplicate_rows:,}"
    )


st.divider()


# =========================================================
# DATA QUALITY
# =========================================================

st.subheader("🔍 Data Quality")


total_cells = df.shape[0] * df.shape[1]

missing_values = int(
    df.isnull().sum().sum()
)

duplicate_rows = int(
    df.duplicated().sum()
)


if total_cells > 0:

    completeness = (
        (total_cells - missing_values)
        / total_cells
    ) * 100

else:

    completeness = 0


if df.shape[0] > 0:

    duplicate_percentage = (
        duplicate_rows / df.shape[0]
    ) * 100

else:

    duplicate_percentage = 0


quality_col1, quality_col2 = st.columns(2)


with quality_col1:

    st.markdown("### Data Completeness")

    st.progress(
        min(max(completeness / 100, 0), 1)
    )

    st.write(
        f"**{completeness:.2f}%** of the dataset is complete."
    )


with quality_col2:

    st.markdown("### Duplicate Rate")

    st.progress(
        min(max(duplicate_percentage / 100, 0), 1)
    )

    st.write(
        f"**{duplicate_percentage:.2f}%** of rows are duplicates."
    )


st.divider()


# =========================================================
# COLUMN INFORMATION
# =========================================================

st.subheader("📋 Column Information")


column_info = df.dtypes.astype(str).reset_index()

column_info.columns = [
    "Column",
    "Data Type"
]


column_info["Missing Values"] = [
    int(df[column].isnull().sum())
    for column in column_info["Column"]
]


column_info["Unique Values"] = [
    int(df[column].nunique())
    for column in column_info["Column"]
]


st.dataframe(
    column_info,
    use_container_width=True,
    hide_index=True
)


st.divider()


# =========================================================
# NUMERICAL SUMMARY
# =========================================================

st.subheader("📊 Numerical Summary")


numeric_df = df.select_dtypes(
    include="number"
)


if not numeric_df.empty:

    numerical_summary = pd.DataFrame({
        "Column": numeric_df.columns,
        "Mean": numeric_df.mean().round(2).values,
        "Median": numeric_df.median().round(2).values,
        "Minimum": numeric_df.min().round(2).values,
        "Maximum": numeric_df.max().round(2).values,
        "Std. Deviation": numeric_df.std().round(2).values
    })

    st.dataframe(
        numerical_summary,
        use_container_width=True,
        hide_index=True
    )

else:

    st.info(
        "ℹ️ No numerical columns are available "
        "for statistical summary."
    )


st.divider()


# =========================================================
# QUICK VISUALIZATION
# =========================================================

st.subheader("📈 Quick Visualization")


numeric_columns = numeric_df.columns.tolist()


if numeric_columns:

    selected_column = st.selectbox(
        "Select a numerical column",
        numeric_columns
    )

    chart_type = st.selectbox(
        "Select chart type",
        [
            "Histogram",
            "Box Plot"
        ]
    )


    if chart_type == "Histogram":

        fig = px.histogram(
            df,
            x=selected_column,
            title=f"Distribution of {selected_column}",
            marginal="box",
            nbins=30
        )

    else:

        fig = px.box(
            df,
            y=selected_column,
            title=f"Box Plot of {selected_column}"
        )


    fig.update_layout(
        height=500,
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=20
        )
    )


    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "ℹ️ Quick visualization requires "
        "at least one numerical column."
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
# QUICK ACTIONS
# =========================================================

st.subheader("⚡ Quick Actions")


col1, col2, col3, col4 = st.columns(4)


with col1:

    if st.button(
        "🧹 Clean Dataset",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Cleaning.py"
        )


with col2:

    if st.button(
        "📊 Statistics",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Statistics.py"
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
        "📄 Export",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Export.py"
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

        Analyze • Visualize • Understand

    </div>
    """,
    unsafe_allow_html=True
)