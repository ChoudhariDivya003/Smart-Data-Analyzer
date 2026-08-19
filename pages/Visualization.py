import streamlit as st

from utils.charts import (
    get_numeric_columns,
    get_categorical_columns,
    generate_chart
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Visualization | Smart Data Analyzer",
    page_icon="📈",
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

    st.title("📈 Data Visualization")

    st.warning(
        "⚠️ Please upload a dataset before creating visualizations."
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
# HEADER
# =========================================================

st.title("📈 Data Visualization")

st.markdown(
    """
    Create interactive visualizations from your dataset
    without writing any code.
    """
)

st.divider()


# =========================================================
# COLUMN INFORMATION
# =========================================================

numeric_columns = get_numeric_columns(df)
categorical_columns = get_categorical_columns(df)
all_columns = list(df.columns)


# =========================================================
# DATASET OVERVIEW
# =========================================================

st.subheader("📊 Dataset Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Rows",
        f"{df.shape[0]:,}"
    )

with col2:

    st.metric(
        "Columns",
        f"{df.shape[1]:,}"
    )

with col3:

    st.metric(
        "Numeric Columns",
        len(numeric_columns)
    )

with col4:

    st.metric(
        "Categorical Columns",
        len(categorical_columns)
    )


st.divider()


# =========================================================
# CHART SELECTION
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

    if not all_columns:

        st.warning("No columns are available.")

    else:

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
                    "⚠️ Bar Chart requires at least one numerical column."
                )


# =========================================================
# LINE CHART
# =========================================================

elif chart_type == "Line Chart":

    if not all_columns:

        st.warning("No columns are available.")

    else:

        st.info(
            "💡 For a meaningful trend, select a Date/Time "
            "or ordered numerical column for the X-axis."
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
                    "⚠️ Line Chart requires a numerical Y-axis."
                )


# =========================================================
# PIE CHART
# =========================================================

elif chart_type == "Pie Chart":

    if all_columns:

        x_column = st.selectbox(
            "Select Category Column",
            categorical_columns
            if categorical_columns
            else all_columns,
            key="pie_column"
        )

        st.info(
            "💡 Pie charts work best with categorical columns "
            "containing a limited number of categories."
        )

    else:

        st.warning("No columns are available.")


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

        st.info(
            "💡 Histogram shows the distribution of numerical values."
        )

    else:

        st.warning(
            "⚠️ Histogram requires at least one numerical column."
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
                column
                for column in numeric_columns
                if column != x_column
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
            "columns for a Scatter Plot."
        )


# =========================================================
# BOX PLOT
# =========================================================

elif chart_type == "Box Plot":

    if numeric_columns:

        col1, col2 = st.columns(2)

        with col1:

            if categorical_columns:

                x_column = st.selectbox(
                    "Category Column",
                    categorical_columns,
                    key="box_x"
                )

            else:

                st.info(
                    "No categorical column found. "
                    "The chart will use the numerical column directly."
                )

                x_column = None

        with col2:

            y_column = st.selectbox(
                "Numerical Column",
                numeric_columns,
                key="box_y"
            )

    else:

        st.warning(
            "⚠️ Box Plot requires at least one numerical column."
        )


# =========================================================
# COUNT PLOT
# =========================================================

elif chart_type == "Count Plot":

    if all_columns:

        x_column = st.selectbox(
            "Select Category Column",
            categorical_columns
            if categorical_columns
            else all_columns,
            key="count_column"
        )

        st.info(
            "💡 Count Plot displays how frequently each category occurs."
        )

    else:

        st.warning("No columns are available.")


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
            f"✅ Using {len(numeric_columns)} numerical columns "
            "for correlation analysis."
        )


st.divider()


# =========================================================
# GENERATE BUTTON
# =========================================================

if st.button(
    "🚀 Generate Visualization",
    use_container_width=True,
    type="primary"
):

    try:

        # -------------------------------------------------
        # VALIDATION
        # -------------------------------------------------

        if chart_type in [
            "Bar Chart",
            "Line Chart",
            "Scatter Plot"
        ]:

            if x_column is None or y_column is None:

                st.error(
                    "⚠️ Please select both X-axis and Y-axis."
                )

                st.stop()


        elif chart_type == "Box Plot":

            if y_column is None:

                st.error(
                    "⚠️ Please select a numerical column."
                )

                st.stop()


        elif chart_type in [
            "Pie Chart",
            "Histogram",
            "Count Plot"
        ]:

            if x_column is None:

                st.error(
                    "⚠️ Please select a column."
                )

                st.stop()


        elif chart_type == "Heatmap":

            if len(numeric_columns) < 2:

                st.error(
                    "⚠️ Heatmap requires at least two numerical columns."
                )

                st.stop()


        # -------------------------------------------------
        # GENERATE CHART
        # -------------------------------------------------

        with st.spinner(
            "Generating visualization..."
        ):

            fig = generate_chart(
                df=df,
                chart_type=chart_type,
                x_column=x_column,
                y_column=y_column
            )


        # -------------------------------------------------
        # DISPLAY CHART
        # -------------------------------------------------

        if fig is not None:

            st.success(
                f"✅ {chart_type} generated successfully."
            )

            st.subheader(
                f"📊 {chart_type}"
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        else:

            st.error(
                "❌ Unable to generate the selected chart. "
                "Please check the selected columns."
            )


    except Exception as e:

        st.error(
            f"❌ Error generating visualization: {e}"
        )


# =========================================================
# DATASET PREVIEW
# =========================================================

st.divider()

st.subheader("📄 Dataset Preview")

st.dataframe(
    df.head(20),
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
        "💡 Insights",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Insights.py"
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

        <span style="font-size:13px;">
            Analyze • Visualize • Understand
        </span>

    </div>
    """,
    unsafe_allow_html=True
)