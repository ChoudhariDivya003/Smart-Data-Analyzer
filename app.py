import streamlit as st
from PIL import Image

from utils.insights import generate_all_insights


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Smart Data Analyzer",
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
# HOME PAGE
# =========================================================

def home_page():

    # =====================================================
    # LOAD IMAGES
    # =====================================================

    try:
        logo = Image.open("assets/logo.png")
        banner = Image.open("assets/banner.png")
    except FileNotFoundError:
        logo = None
        banner = None

    # =====================================================
    # SIDEBAR BRANDING
    # =====================================================

    with st.sidebar:

        if logo:
            st.image(
                logo,
                width=180
            )

        st.markdown(
            "## Smart Data Analyzer"
        )

        st.caption(
            "AI Powered Analytics Platform"
        )

    # =====================================================
    # HERO SECTION
    # =====================================================

    if banner:
        st.image(
            banner,
            use_container_width=True
        )

    st.title(
        "📊 Smart Data Analyzer"
    )

    st.markdown(
        "Transform raw data into meaningful insights, "
        "interactive visualizations and actionable analysis."
    )

    st.divider()

    # =====================================================
    # CHECK DATASET
    # =====================================================

    if "cleaned_df" not in st.session_state:

        st.info(
            "👋 Welcome! Upload a CSV or Excel dataset "
            "to start analyzing your data."
        )

        # =================================================
        # PROJECT WORKFLOW
        # =================================================

        st.subheader(
            "🚀 How It Works"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown(
                """
                ### 📂 Upload Data

                Import CSV and Excel datasets
                and preview your data instantly.
                """
            )

        with col2:

            st.markdown(
                """
                ### 🧹 Clean Data

                Handle missing values,
                duplicates and data types.
                """
            )

        with col3:

            st.markdown(
                """
                ### 📊 Analyze Data

                Explore statistics,
                visualizations and insights.
                """
            )

        st.divider()

        st.subheader(
            "🚀 Ready to get started?"
        )

        if st.button(
            "📂 Go to Upload",
            use_container_width=True
        ):
            st.switch_page(
                "pages/Upload.py"
            )

        st.stop()

    # =====================================================
    # DATASET
    # =====================================================

    df = st.session_state.cleaned_df

    # =====================================================
    # DATASET OVERVIEW
    # =====================================================

    st.subheader(
        "📊 Dataset Overview"
    )

    col1, col2, col3, col4 = st.columns(4)

    with col1:

        st.metric(
            "Total Rows",
            f"{df.shape[0]:,}"
        )

    with col2:

        st.metric(
            "Total Columns",
            f"{df.shape[1]:,}"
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

    # =====================================================
    # DATASET PREVIEW
    # =====================================================

    st.subheader(
        "📄 Dataset Preview"
    )

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    # =====================================================
    # ANALYSIS WORKFLOW
    # =====================================================

    st.subheader(
        "🧭 Analysis Workflow"
    )

    st.markdown(
        """
        Follow these steps to get the best results from
        your dataset:

        **1️⃣ Upload → 2️⃣ Clean → 3️⃣ Statistics → 4️⃣ Visualization → 5️⃣ Insights → 6️⃣ Export**
        """
    )

    st.divider()

    # =====================================================
    # QUICK ACTIONS
    # =====================================================

    st.subheader(
        "⚡ Quick Actions"
    )

    # -----------------------------------------------------
    # ROW 1
    # -----------------------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:

        if st.button(
            "📂 Upload / Change Dataset",
            use_container_width=True
        ):

            st.switch_page(
                "pages/Upload.py"
            )

    with col2:

        if st.button(
            "🧹 Clean Dataset",
            use_container_width=True
        ):

            st.switch_page(
                "pages/Cleaning.py"
            )

    with col3:

        if st.button(
            "📊 Statistical Analysis",
            use_container_width=True
        ):

            st.switch_page(
                "pages/Statistics.py"
            )

    # -----------------------------------------------------
    # ROW 2
    # -----------------------------------------------------

    col1, col2, col3 = st.columns(3)

    with col1:

        if st.button(
            "📈 Create Visualization",
            use_container_width=True
        ):

            st.switch_page(
                "pages/Visualization.py"
            )

    with col2:

        if st.button(
            "💡 View Insights",
            use_container_width=True
        ):

            st.switch_page(
                "pages/Insights.py"
            )

    with col3:

        if st.button(
            "📄 Export Results",
            use_container_width=True
        ):

            st.switch_page(
                "pages/Export.py"
            )

    st.divider()

    # =====================================================
    # AUTOMATED INSIGHTS
    # =====================================================

    st.subheader(
        "💡 Key Insights"
    )

    try:

        insights = generate_all_insights(
            df
        )

        if insights:

            for insight in insights[:5]:

                st.info(
                    insight
                )

            if len(insights) > 5:

                st.caption(
                    f"{len(insights) - 5} more insights "
                    "are available on the Insights page."
                )

        else:

            st.info(
                "No insights available for this dataset."
            )

    except Exception:

        st.warning(
            "Unable to generate automated insights "
            "for this dataset."
        )

    st.divider()

    # =====================================================
    # FOOTER
    # =====================================================

    st.markdown(
        """
        <div style="text-align:center; padding:20px;">

            <p>
                📊 <b>Smart Data Analyzer</b>
            </p>

            <p style="font-size:13px;">
                Analyze • Visualize • Understand
            </p>

        </div>
        """,
        unsafe_allow_html=True
    )


# =========================================================
# STREAMLIT NAVIGATION
# =========================================================

home = st.Page(
    home_page,
    title="Home",
    icon="🏠",
    default=True
)

upload = st.Page(
    "pages/Upload.py",
    title="Upload",
    icon="📂"
)

cleaning = st.Page(
    "pages/Cleaning.py",
    title="Cleaning",
    icon="🧹"
)

statistics = st.Page(
    "pages/Statistics.py",
    title="Statistics",
    icon="📊"
)

dashboard = st.Page(
    "pages/Dashboard.py",
    title="Dashboard",
    icon="📊"
)

visualization = st.Page(
    "pages/Visualization.py",
    title="Visualization",
    icon="📈"
)

insights = st.Page(
    "pages/Insights.py",
    title="Insights",
    icon="💡"
)

export = st.Page(
    "pages/Export.py",
    title="Export",
    icon="📄"
)


# =========================================================
# NAVIGATION
# =========================================================

pg = st.navigation(
    [
        home,
        upload,
        cleaning,
        statistics,
        dashboard,
        visualization,
        insights,
        export
    ],
    position="sidebar"
)


# =========================================================
# RUN SELECTED PAGE
# =========================================================

pg.run()