import streamlit as st
from PIL import Image

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Smart Data Analyzer",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# LOAD CSS
# ==========================================

with open("styles/style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

# ==========================================
# LOAD IMAGES
# ==========================================

logo = Image.open("assets/logo.png")
banner = Image.open("assets/banner.png")

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.image(logo, width=180)

    st.markdown(
        """
        <h2 style="text-align:center;color:white;margin-bottom:0;">
            Smart Data Analyzer
        </h2>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <p style="text-align:center;color:#94A3B8;font-size:14px;">
            AI Powered Analytics Platform
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.divider()

    st.page_link("app.py", label="🏠 Home")
    st.page_link("pages/Upload.py", label="📂 Upload Dataset")
    st.page_link("pages/Cleaning.py", label="🧹 Data Cleaning")
    st.page_link("pages/Statistics.py", label="📊 Statistics")
    st.page_link("pages/Visualization.py", label="📈 Visualization")
    st.page_link("pages/Insights.py", label="💡 Insights")

    st.divider()

    st.caption("Version 1.0")
    st.caption("Made with ❤️ by Divya")

# ==========================================
# HERO BANNER
# ==========================================

st.image(banner, use_container_width=True)

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# HERO CONTENT
# ==========================================

left, right = st.columns([2.2, 1])

with left:

    st.markdown(
        """
        <h1 style="color:white;font-size:48px;margin-bottom:10px;">
            Transform Raw Data Into
            <span style="color:#38BDF8;">Business Insights</span>
        </h1>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <p style="font-size:20px;color:#CBD5E1;">
            Upload your CSV or Excel datasets and instantly
            clean, analyze, visualize and generate
            meaningful business insights.
        </p>
        """,
        unsafe_allow_html=True,
    )

    st.button("🚀 Start Analyzing")

with right:

    st.markdown("### 📌 Quick Overview")

    st.write("✅ CSV & Excel Support")

    st.write("✅ Interactive Charts")

    st.write("✅ Automatic Statistics")

    st.write("✅ Data Cleaning")

    st.write("✅ Business Insights")

    st.write("✅ Export Reports")

# ==========================================
# FEATURES
# ==========================================

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    """
    <h2 style="text-align:center;color:white;">
        Core Features
    </h2>
    """,
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns(3)

with c1:
    st.info("📂 **Upload Dataset**\n\nImport CSV and Excel files.")

with c2:
    st.info("🧹 **Clean Data**\n\nHandle duplicates and missing values.")

with c3:
    st.info("📊 **Statistics**\n\nAutomatic statistical summary.")

c4, c5, c6 = st.columns(3)

with c4:
    st.info("📈 **Visualization**\n\nGenerate beautiful charts.")

with c5:
    st.info("💡 **Insights**\n\nDiscover business trends.")

with c6:
    st.info("📄 **Export**\n\nDownload reports instantly.")

# ==========================================
# WHY CHOOSE US
# ==========================================

st.markdown("<br>", unsafe_allow_html=True)

st.markdown(
    """
    <h2 style="text-align:center;color:white;">
        Why Choose Smart Data Analyzer?
    </h2>
    """,
    unsafe_allow_html=True,
)

w1, w2, w3, w4 = st.columns(4)

with w1:
    st.success("⚡ Fast Processing")

with w2:
    st.success("📊 Interactive Dashboard")

with w3:
    st.success("🤖 AI Ready")

with w4:
    st.success("📄 Export Reports")

# ==========================================
# FOOTER
# ==========================================

st.markdown("<br><br>", unsafe_allow_html=True)

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center">

    <h3 style="color:white;">
        Smart Data Analyzer
    </h3>

    <p style="color:#94A3B8;">
        Built with ❤️ using Python, Streamlit, Pandas,
        NumPy, Matplotlib and Plotly
    </p>

    </div>
    """,
    unsafe_allow_html=True,
)