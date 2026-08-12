import streamlit as st

from utils.charts import (
    get_numeric_columns,
    get_categorical_columns,
    generate_chart
)


# =========================================================
# Page Configuration
# =========================================================

st.set_page_config(
    page_title="Visualization | Smart Data Analyzer",
    page_icon="📈",
    layout="wide"
)


# =========================================================
# Dataset Check
# =========================================================

if "cleaned_df" not in st.session_state:

    st.warning(
        "⚠️ Please upload a dataset before creating visualizations."
    )

    st.stop()


df = st.session_state.cleaned_df


# =========================================================
# Header
# =========================================================

st.title("📈 Data Visualization")

st.markdown(
    """
    Create interactive visualizations from your dataset
    without writing any code.
    """
)


# =========================================================
# Column Information
# =========================================================

numeric_columns = get_numeric_columns(df)

categorical_columns = get_categorical_columns(df)

all_columns = list(df.columns)


# =========================================================
# Dataset Overview
# =========================================================

st.subheader("📊 Dataset Overview")

col1, col2, col3 = st.columns(3)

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
        "Numeric Columns",
        len(numeric_columns)
    )


st.divider()


# =========================================================
# Chart Selection
# =========================================================

st.subheader("🎨 Create Visualization")

chart_type = st.selectbox(
    "Select Chart Type",
    [
        "Bar Chart",
        "Line Chart",
        "Pie Chart",
        "Histogram",
        "Scatter Plot",
        "Box Plot",
        "Count Plot",
        "Heatmap"
    ]
)


x_column = None
y_column = None


# =========================================================
# BAR CHART
# =========================================================

if chart_type == "Bar Chart":

    col1, col2 = st.columns(2)

    with col1:

        x_column = st.selectbox(
            "X-Axis",
            categorical_columns
            if categorical_columns
            else all_columns,
            key="bar_x"
        )

    with col2:

        if numeric_columns:

            y_column = st.selectbox(
                "Y-Axis",
                numeric_columns,
                key="bar_y"
            )

        else:

            st.warning(
                "Bar chart requires a numerical column."
            )


# =========================================================
# LINE CHART
# =========================================================

elif chart_type == "Line Chart":

    st.info(
        "💡 For a meaningful trend, select a Date/Time or "
        "ordered numerical column for X-axis."
    )

    col1, col2 = st.columns(2)

    with col1:

        x_column = st.selectbox(
            "X-Axis",
            all_columns,
            key="line_x"
        )

    with col2:

        if numeric_columns:

            y_column = st.selectbox(
                "Y-Axis",
                numeric_columns,
                key="line_y"
            )

        else:

            st.warning(
                "Line chart requires a numerical Y-axis."
            )


# =========================================================
# PIE CHART
# =========================================================

elif chart_type == "Pie Chart":

    x_column = st.selectbox(
        "Select Category Column",
        categorical_columns
        if categorical_columns
        else all_columns,
        key="pie_column"
    )


# =========================================================
# HISTOGRAM
# =========================================================

elif chart_type == "Histogram":

    if numeric_columns:

        x_column = st.selectbox(
            "Select Numerical Column",
            numeric_columns,
            key="hist_column"
        )

    else:

        st.warning(
            "Histogram requires a numerical column."
        )


# =========================================================
# SCATTER PLOT
# =========================================================

elif chart_type == "Scatter Plot":

    st.info(
        "💡 Scatter Plot requires TWO numerical columns."
    )

    if len(numeric_columns) >= 2:

        col1, col2 = st.columns(2)

        with col1:

            x_column = st.selectbox(
                "X-Axis",
                numeric_columns,
                key="scatter_x"
            )

        with col2:

            y_options = [
                col for col in numeric_columns
                if col != x_column
            ]

            if y_options:

                y_column = st.selectbox(
                    "Y-Axis",
                    y_options,
                    key="scatter_y"
                )

    else:

        st.warning(
            "⚠️ Your dataset needs at least two numerical "
            "columns for a scatter plot."
        )


# =========================================================
# BOX PLOT
# =========================================================

elif chart_type == "Box Plot":

    col1, col2 = st.columns(2)

    with col1:

        x_column = st.selectbox(
            "Category Column",
            categorical_columns
            if categorical_columns
            else all_columns,
            key="box_x"
        )

    with col2:

        if numeric_columns:

            y_column = st.selectbox(
                "Numerical Column",
                numeric_columns,
                key="box_y"
            )

        else:

            st.warning(
                "Box plot requires a numerical column."
            )


# =========================================================
# COUNT PLOT
# =========================================================

elif chart_type == "Count Plot":

    x_column = st.selectbox(
        "Select Category Column",
        categorical_columns
        if categorical_columns
        else all_columns,
        key="count_column"
    )


# =========================================================
# HEATMAP
# =========================================================

elif chart_type == "Heatmap":

    if len(numeric_columns) < 2:

        st.warning(
            "⚠️ Heatmap requires at least two numerical columns."
        )

    else:

        st.success(
            f"Using {len(numeric_columns)} numerical columns."
        )


st.divider()


# =========================================================
# Generate Button
# =========================================================

if st.button(
    "🚀 Generate Visualization",
    use_container_width=True
):

    try:

        # ---------------------------------------------
        # Validation
        # ---------------------------------------------

        if chart_type in [
            "Bar Chart",
            "Line Chart",
            "Scatter Plot",
            "Box Plot"
        ]:

            if x_column is None or y_column is None:

                st.error(
                    "Please select both X-axis and Y-axis."
                )

                st.stop()


        elif chart_type in [
            "Pie Chart",
            "Histogram",
            "Count Plot"
        ]:

            if x_column is None:

                st.error(
                    "Please select a column."
                )

                st.stop()


        elif chart_type == "Heatmap":

            if len(numeric_columns) < 2:

                st.error(
                    "Heatmap requires at least two numerical columns."
                )

                st.stop()


        # ---------------------------------------------
        # Generate Chart
        # ---------------------------------------------

        fig = generate_chart(
            df=df,
            chart_type=chart_type,
            x_column=x_column,
            y_column=y_column
        )


        # ---------------------------------------------
        # Display
        # ---------------------------------------------

        if fig is not None:

            st.subheader(
                f"📊 {chart_type}"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.error(
                "Unable to generate the selected chart."
            )


    except Exception as e:

        st.error(
            f"❌ Error generating visualization: {e}"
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