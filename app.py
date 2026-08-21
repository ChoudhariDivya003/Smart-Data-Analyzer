import streamlit as st

from components.brand import (
    sidebar_brand,
    hero,
    hero_compact,
    steps,
    features,
)
from components.headers import footer
from components.metric_cards import metric_card

from utils.insights import generate_all_insights
from utils.theme import apply_theme


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Smart Data Analyzer",
    page_icon="assets/favicon.png",
    layout="wide",
    initial_sidebar_state="expanded"
)

apply_theme()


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
# HOME PAGE
# =========================================================

def home_page():

    # -----------------------------------------------------
    # EMPTY STATE
    # -----------------------------------------------------

    if "cleaned_df" not in st.session_state:

        hero(
            "Turn a spreadsheet into answers. Upload a CSV or "
            "Excel file and get a full profile, cleaning tools, "
            "charts and an exportable report.",
            chips=[
                "CSV &amp; Excel",
                "8 chart types",
                "PDF &amp; Excel export",
                "No setup",
            ],
        )

        left, middle, right = st.columns([1, 1.4, 1])

        with middle:

            if st.button(
                "Upload a dataset",
                type="primary",
                use_container_width=True
            ):
                st.switch_page("pages/Upload.py")

        st.subheader("How it works")

        steps([
            ("Upload",
             "Drop in a CSV or Excel file. Column types are "
             "detected on arrival."),
            ("Clean",
             "Handle missing values, duplicates and type "
             "mismatches in a few clicks."),
            ("Analyze",
             "Read distributions, correlations and summary "
             "statistics across every column."),
            ("Export",
             "Take the cleaned data, the charts and a written "
             "report away with you."),
        ])

        st.subheader("What you can do")

        features([
            ("azure", "Dataset profile",
             "Row and column counts, dtypes, memory footprint "
             "and a live preview the moment a file lands."),
            ("sky", "Summary statistics",
             "Mean, median, spread, skew and kurtosis for every "
             "numeric column, plus value counts for categories."),
            ("teal", "Cleaning tools",
             "Fill or drop missing values, remove duplicates "
             "and convert column types without writing code."),
            ("gold", "Visual analysis",
             "Bar, line, scatter, box, pie, histogram and "
             "correlation heatmaps, themed to match."),
            ("violet", "Automatic insights",
             "Plain-language findings about distributions, "
             "outliers, correlations and data quality."),
            ("coral", "Export anywhere",
             "Cleaned CSV or Excel, a statistics workbook, and "
             "a formatted PDF analysis report."),
        ])

        footer()

        st.stop()

    # -----------------------------------------------------
    # LOADED STATE
    # -----------------------------------------------------

    df = st.session_state.cleaned_df

    missing = int(df.isnull().sum().sum())

    hero_compact(df.shape[0], df.shape[1], missing)

    # --- Overview ----------------------------------------

    st.subheader("Dataset overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        metric_card("Rows", f"{df.shape[0]:,}")

    with col2:
        metric_card("Columns", f"{df.shape[1]:,}")

    with col3:
        metric_card("Missing", f"{missing:,}")

    with col4:
        metric_card("Duplicates", f"{int(df.duplicated().sum()):,}")

    # --- Preview -----------------------------------------

    st.subheader("Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )

    # --- Quick actions -----------------------------------

    st.subheader("Where to next")

    destinations = [
        ("Upload or replace dataset", "pages/Upload.py"),
        ("Clean dataset", "pages/Cleaning.py"),
        ("Statistical analysis", "pages/Statistics.py"),
        ("Build visualizations", "pages/Visualization.py"),
        ("Read insights", "pages/Insights.py"),
        ("Export results", "pages/Export.py"),
    ]

    for row_start in range(0, len(destinations), 3):

        columns = st.columns(3)

        for column, (label, target) in zip(
            columns, destinations[row_start:row_start + 3]
        ):

            with column:

                if st.button(label, use_container_width=True):
                    st.switch_page(target)

    # --- Insights ----------------------------------------

    st.subheader("Key insights")

    try:

        insights = generate_all_insights(df)

        if insights:

            for insight in insights[:5]:
                st.info(insight)

            if len(insights) > 5:

                st.caption(
                    f"{len(insights) - 5} more on the Insights page"
                )

        else:
            st.info("No insights available for this dataset.")

    except Exception:

        st.warning(
            "Insights could not be generated for this dataset."
        )

    footer()


# =========================================================
# SIDEBAR BRANDING
# =========================================================
#
# At module level, so the lockup renders on every page.
# It used to sit inside home_page(), which meant the sidebar
# was unbranded everywhere except Home.

sidebar_brand()


# =========================================================
# NAVIGATION
# =========================================================

pg = st.navigation(
    [
        st.Page(home_page, title="Home", icon=":material/home:",
                default=True),
        st.Page("pages/Upload.py", title="Upload",
                icon=":material/upload_file:"),
        st.Page("pages/Cleaning.py", title="Cleaning",
                icon=":material/cleaning_services:"),
        st.Page("pages/Statistics.py", title="Statistics",
                icon=":material/functions:"),
        st.Page("pages/Dashboard.py", title="Dashboard",
                icon=":material/dashboard:"),
        st.Page("pages/Visualization.py", title="Visualization",
                icon=":material/insights:"),
        st.Page("pages/Insights.py", title="Insights",
                icon=":material/lightbulb:"),
        st.Page("pages/Export.py", title="Export",
                icon=":material/download:"),
    ],
    position="sidebar"
)

pg.run()
