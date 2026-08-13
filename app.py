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

with open("styles/style.css", encoding="utf-8") as css:
    st.markdown(
        f"<style>{css.read()}</style>",
        unsafe_allow_html=True
    )


# =========================================================
# LOAD IMAGES
# =========================================================

logo = Image.open("assets/logo.png")
banner = Image.open("assets/banner.png")


# =========================================================
# SIDEBAR
# =========================================================

with st.sidebar:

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

    st.markdown("---")

    # -----------------------------------------------------
    # Main Navigation
    # -----------------------------------------------------

    st.page_link(
        "app.py",
        label="🏠 Home"
    )

    st.page_link(
        "pages/Upload.py",
        label="📂 Upload"
    )

    st.page_link(
        "pages/Cleaning.py",
        label="🧹 Cleaning"
    )

    st.page_link(
        "pages/Statistics.py",
        label="📊 Statistics"
    )

    st.page_link(
        "pages/Visualization.py",
        label="📈 Visualization"
    )

    st.page_link(
        "pages/Insights.py",
        label="💡 Insights"
    )

    st.page_link(
        "pages/Export.py",
        label="📄 Export"
    )

    st.markdown("---")

    st.caption(
        "Smart Data Analyzer v1.0"
    )


# =========================================================
# HERO SECTION
# =========================================================

st.image(
    banner,
    use_container_width=True
)

st.markdown(
    """
    <div class="hero-content">

        <h1>📊 Smart Data Analyzer</h1>

        <p>
            Transform raw data into meaningful insights,
            interactive visualizations and actionable analysis.
        </p>

    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# CHECK DATASET
# =========================================================

if "cleaned_df" not in st.session_state:

    st.info(
        "👋 Welcome! Upload a CSV or Excel dataset "
        "to start analyzing your data."
    )

    # -----------------------------------------------------
    # Introduction Cards
    # -----------------------------------------------------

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
            ### 💡 Generate Insights

            Discover patterns, correlations
            and useful data observations.
            """
        )

    st.divider()

    # -----------------------------------------------------
    # Getting Started
    # -----------------------------------------------------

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


# =========================================================
# DATASET
# =========================================================

df = st.session_state.cleaned_df


# =========================================================
# DATASET OVERVIEW
# =========================================================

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


# =========================================================
# DATASET PREVIEW
# =========================================================

st.subheader(
    "📄 Dataset Preview"
)

st.dataframe(
    df.head(10),
    use_container_width=True,
    hide_index=True
)


st.divider()


# =========================================================
# ANALYSIS WORKFLOW
# =========================================================

st.subheader(
    "🚀 Analysis Workflow"
)

st.markdown(
    """
    Follow these steps to get the most out of your dataset:
    """
)


# ---------------------------------------------------------
# Workflow Steps
# ---------------------------------------------------------

steps = [

    (
        "1",
        "📂 Upload",
        "Upload your CSV or Excel dataset."
    ),

    (
        "2",
        "🧹 Clean",
        "Handle missing values, duplicates and data types."
    ),

    (
        "3",
        "📊 Analyze",
        "Explore statistical summaries and distributions."
    ),

    (
        "4",
        "📈 Visualize",
        "Create charts and explore patterns."
    ),

    (
        "5",
        "💡 Insights",
        "Discover meaningful patterns and business insights."
    ),

    (
        "6",
        "📄 Export",
        "Download your cleaned data and analysis reports."
    )

]


for number, title, description in steps:

    col1, col2, col3 = st.columns(
        [0.6, 2, 6]
    )

    with col1:

        st.markdown(
            f"### {number}"
        )

    with col2:

        st.markdown(
            f"### {title}"
        )

    with col3:

        st.markdown(
            description
        )

    st.divider()


# =========================================================
# CONTINUE ANALYSIS
# =========================================================

st.subheader(
    "➡️ Continue Analysis"
)


col1, col2, col3 = st.columns(3)


with col1:

    if st.button(
        "🧹 Go to Cleaning",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Cleaning.py"
        )


with col2:

    if st.button(
        "📊 Go to Statistics",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Statistics.py"
        )


with col3:

    if st.button(
        "📈 Go to Visualization",
        use_container_width=True
    ):

        st.switch_page(
            "pages/Visualization.py"
        )


st.divider()


# =========================================================
# AUTOMATED INSIGHTS
# =========================================================

st.subheader(
    "💡 Key Insights"
)


insights = generate_all_insights(
    df
)


if insights:

    # -----------------------------------------------------
    # Show first 5 insights on Home page
    # -----------------------------------------------------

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


st.divider()


# =========================================================
# FOOTER
# =========================================================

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