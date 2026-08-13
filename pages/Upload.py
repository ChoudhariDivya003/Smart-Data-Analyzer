import streamlit as st

from components.headers import page_header
from components.metric_cards import metric_card
from components.tables import preview_table
from components.uploader import upload_box

from utils.file_handler import load_file, dataset_info


# --------------------------
# Page Configuration
# --------------------------

st.set_page_config(
    page_title="Upload Dataset",
    page_icon="📂",
    layout="wide"
)

# --------------------------
# Header
# --------------------------

page_header(
    title="Upload Dataset",
    subtitle="Upload CSV or Excel datasets for analysis.",
    icon="📂"
)

# --------------------------
# Upload File
# --------------------------

uploaded_file = upload_box()

# --------------------------
# Process Uploaded File
# --------------------------

if uploaded_file is not None:

    df = load_file(uploaded_file)

    if df is not None:

        st.session_state.original_df = df.copy()
        st.session_state.cleaned_df = df.copy()

        st.success("✅ Dataset Uploaded Successfully")

        info = dataset_info(df)

        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            metric_card("Rows", info["Rows"], "📄")

        with col2:
            metric_card("Columns", info["Columns"], "📊")

        with col3:
            metric_card("Missing", info["Missing Values"], "⚠️")

        with col4:
            metric_card("Duplicates", info["Duplicate Rows"], "🧹")

        with col5:
            metric_card("Memory", info["Memory Usage (MB)"], "💾")

        st.divider()

        preview_table(df)

        st.divider()

        st.subheader("ℹ Dataset Information")

        left, right = st.columns(2)

        with left:

            st.markdown("### Column Names")

            st.write(list(df.columns))

        with right:

            st.markdown("### Data Types")

            datatype_df = df.dtypes.astype(str).reset_index()

            datatype_df.columns = ["Column", "Data Type"]

            st.dataframe(
                datatype_df,
                hide_index=True,
                use_container_width=True
            )