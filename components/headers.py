import streamlit as st


def page_header(title, subtitle, icon="📊"):

    st.markdown(
        f"""
        <div style="
            padding:25px;
            border-radius:18px;
            background:linear-gradient(135deg,#1E293B,#0F172A);
            border:1px solid #334155;
            margin-bottom:25px;
        ">

        <h1 style="
            color:white;
            margin-bottom:8px;
            font-size:42px;
        ">
        {icon} {title}
        </h1>

        <p style="
            color:#CBD5E1;
            font-size:18px;
            margin-bottom:0;
        ">
        {subtitle}
        </p>

        </div>
        """,
        unsafe_allow_html=True
    )