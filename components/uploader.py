import streamlit as st


def upload_box():

    uploaded_file = st.file_uploader(
        "",
        type=["csv", "xlsx"],
        help="Supported formats: CSV, Excel"
    )

    return uploaded_file