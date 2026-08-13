import streamlit as st
import pandas as pd
import numpy as np


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Insights | Smart Data Analyzer",
    page_icon="💡",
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

    st.title("💡 Data Insights")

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

st.title("💡 Smart Data Insights")

st.markdown(
    """
    <p style="font-size:17px;">
        Discover patterns, trends, data quality issues and
        important observations from your dataset.
    </p>
    """,
    unsafe_allow_html=True
)

st.divider()


# =========================================================
# DATA HEALTH
# =========================================================

st.subheader("🩺 Dataset Health")


total_rows = df.shape[0]
total_columns = df.shape[1]

missing_values = int(
    df.isnull().sum().sum()
)

duplicate_rows = int(
    df.duplicated().sum()
)

total_cells = total_rows * total_columns


if total_cells > 0:

    completeness = (
        (total_cells - missing_values)
        / total_cells
    ) * 100

else:

    completeness = 0


health_col1, health_col2, health_col3, health_col4 = st.columns(4)


with health_col1:

    st.metric(
        "Rows",
        f"{total_rows:,}"
    )


with health_col2:

    st.metric(
        "Columns",
        f"{total_columns:,}"
    )


with health_col3:

    st.metric(
        "Missing Values",
        f"{missing_values:,}"
    )


with health_col4:

    st.metric(
        "Completeness",
        f"{completeness:.2f}%"
    )


if completeness >= 95 and duplicate_rows == 0:

    st.success(
        "🟢 Excellent dataset quality. "
        "The dataset is highly complete and contains no duplicate rows."
    )

elif completeness >= 80:

    st.warning(
        "🟡 Dataset quality is acceptable, "
        "but some cleaning may still be required."
    )

else:

    st.error(
        "🔴 Dataset requires further cleaning "
        "before reliable analysis."
    )


st.divider()


# =========================================================
# NUMERICAL INSIGHTS
# =========================================================

st.subheader("🔢 Numerical Insights")


numeric_df = df.select_dtypes(
    include="number"
)


if not numeric_df.empty:

    numeric_columns = numeric_df.columns.tolist()

    selected_numeric = st.selectbox(
        "Select a numerical column",
        numeric_columns,
        key="insight_numeric_column"
    )

    series = numeric_df[selected_numeric].dropna()


    if len(series) > 0:

        num_col1, num_col2, num_col3, num_col4 = st.columns(4)


        with num_col1:

            st.metric(
                "Mean",
                f"{series.mean():,.2f}"
            )


        with num_col2:

            st.metric(
                "Median",
                f"{series.median():,.2f}"
            )


        with num_col3:

            st.metric(
                "Minimum",
                f"{series.min():,.2f}"
            )


        with num_col4:

            st.metric(
                "Maximum",
                f"{series.max():,.2f}"
            )


        st.markdown("### 📌 Automatic Observation")


        mean_value = series.mean()
        median_value = series.median()
        min_value = series.min()
        max_value = series.max()


        if mean_value > median_value:

            st.info(
                f"📈 The mean ({mean_value:,.2f}) is higher than "
                f"the median ({median_value:,.2f}), which may indicate "
                f"some higher-value observations affecting the average."
            )

        elif mean_value < median_value:

            st.info(
                f"📉 The mean ({mean_value:,.2f}) is lower than "
                f"the median ({median_value:,.2f}), which may indicate "
                f"some lower-value observations affecting the average."
            )

        else:

            st.info(
                "⚖️ The mean and median are very similar, "
                "suggesting a relatively balanced distribution."
            )


        st.write(
            f"**Range:** {max_value - min_value:,.2f}"
        )


else:

    st.info(
        "ℹ️ No numerical columns are available "
        "for numerical insights."
    )


st.divider()


# =========================================================
# OUTLIER ANALYSIS
# =========================================================

st.subheader("⚠️ Outlier Analysis")


if not numeric_df.empty:

    outlier_results = []


    for column in numeric_df.columns:

        series = numeric_df[column].dropna()


        if len(series) >= 4:

            q1 = series.quantile(0.25)
            q3 = series.quantile(0.75)

            iqr = q3 - q1

            lower_bound = q1 - 1.5 * iqr
            upper_bound = q3 + 1.5 * iqr


            outliers = series[
                (series < lower_bound)
                | (series > upper_bound)
            ]


            outlier_results.append({
                "Column": column,
                "Outlier Count": len(outliers),
                "Outlier %": round(
                    (len(outliers) / len(series)) * 100,
                    2
                )
            })


    if outlier_results:

        outlier_df = pd.DataFrame(
            outlier_results
        )


        st.dataframe(
            outlier_df,
            use_container_width=True,
            hide_index=True
        )


        total_outliers = int(
            outlier_df["Outlier Count"].sum()
        )


        if total_outliers > 0:

            st.warning(
                f"⚠️ {total_outliers:,} potential outlier "
                f"values were detected using the IQR method."
            )

        else:

            st.success(
                "✅ No significant outliers were detected."
            )

    else:

        st.info(
            "Not enough numerical data for outlier analysis."
        )

else:

    st.info(
        "Outlier analysis requires numerical columns."
    )


st.divider()


# =========================================================
# CATEGORICAL INSIGHTS
# =========================================================

st.subheader("🏷️ Categorical Insights")


categorical_df = df.select_dtypes(
    include=["object", "category"]
)


if not categorical_df.empty:

    categorical_columns = categorical_df.columns.tolist()


    selected_category = st.selectbox(
        "Select a categorical column",
        categorical_columns,
        key="insight_category_column"
    )


    value_counts = (
        df[selected_category]
        .value_counts(dropna=False)
        .head(10)
        .reset_index()
    )


    value_counts.columns = [
        selected_category,
        "Count"
    ]


    st.dataframe(
        value_counts,
        use_container_width=True,
        hide_index=True
    )


    if not value_counts.empty:

        top_category = value_counts.iloc[0][
            selected_category
        ]

        top_count = value_counts.iloc[0]["Count"]


        st.info(
            f"🏆 **{top_category}** is the most frequent "
            f"value in **{selected_category}**, appearing "
            f"{int(top_count):,} times."
        )

else:

    st.info(
        "ℹ️ No categorical columns are available "
        "for categorical insights."
    )


st.divider()


# =========================================================
# CORRELATION INSIGHTS
# =========================================================

st.subheader("🔗 Correlation Insights")


if len(numeric_df.columns) >= 2:

    correlation_matrix = numeric_df.corr(
        numeric_only=True
    )


    correlation_pairs = []


    columns = correlation_matrix.columns


    for i in range(len(columns)):

        for j in range(i + 1, len(columns)):

            col_a = columns[i]
            col_b = columns[j]

            correlation = correlation_matrix.loc[
                col_a,
                col_b
            ]


            if not pd.isna(correlation):

                correlation_pairs.append({
                    "Column 1": col_a,
                    "Column 2": col_b,
                    "Correlation": round(
                        correlation,
                        3
                    )
                })


    if correlation_pairs:

        correlation_df = pd.DataFrame(
            correlation_pairs
        )


        correlation_df["Absolute Correlation"] = (
            correlation_df["Correlation"].abs()
        )


        correlation_df = (
            correlation_df
            .sort_values(
                "Absolute Correlation",
                ascending=False
            )
            .drop(
                columns=["Absolute Correlation"]
            )
        )


        st.dataframe(
            correlation_df,
            use_container_width=True,
            hide_index=True
        )


        strongest = correlation_df.iloc[0]


        strength = abs(
            strongest["Correlation"]
        )


        if strength >= 0.7:

            strength_text = "strong"

        elif strength >= 0.4:

            strength_text = "moderate"

        else:

            strength_text = "weak"


        st.info(
            f"🔗 The strongest relationship is between "
            f"**{strongest['Column 1']}** and "
            f"**{strongest['Column 2']}** with a "
            f"{strength_text} correlation of "
            f"**{strongest['Correlation']:.3f}**."
        )


else:

    st.info(
        "At least two numerical columns are required "
        "for correlation analysis."
    )


st.divider()


# =========================================================
# AUTOMATIC DATASET INSIGHTS
# =========================================================

st.subheader("💡 Automatic Dataset Insights")


insights = []


# Dataset size
insights.append(
    f"📊 The dataset contains **{total_rows:,} rows** "
    f"and **{total_columns:,} columns**."
)


# Missing values
if missing_values == 0:

    insights.append(
        "✅ No missing values were detected."
    )

else:

    insights.append(
        f"⚠️ The dataset contains **{missing_values:,} "
        f"missing values**."
    )


# Duplicate values
if duplicate_rows == 0:

    insights.append(
        "✅ No duplicate rows were detected."
    )

else:

    insights.append(
        f"⚠️ **{duplicate_rows:,} duplicate rows** "
        f"were detected."
    )


# Numerical columns
if not numeric_df.empty:

    insights.append(
        f"🔢 The dataset contains "
        f"**{len(numeric_df.columns)} numerical columns**."
    )


# Categorical columns
if not categorical_df.empty:

    insights.append(
        f"🏷️ The dataset contains "
        f"**{len(categorical_df.columns)} categorical columns**."
    )


for insight in insights:

    st.markdown(
        f"- {insight}"
    )


st.divider()


# =========================================================
# QUICK ACTIONS
# =========================================================

st.subheader("⚡ Quick Actions")


col1, col2, col3, col4 = st.columns(4)


with col1:

    if st.button(
        "📊 Dashboard",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Dashboard.py"
        )


with col2:

    if st.button(
        "🧹 Cleaning",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Cleaning.py"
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

        💡 <b>Smart Data Analyzer</b>

        <br>

        Analyze • Visualize • Understand • Discover

    </div>
    """,
    unsafe_allow_html=True
)