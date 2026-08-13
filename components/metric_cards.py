import streamlit as st


def metric_card(title, value, emoji):

    st.markdown(
        f"""
        <div style="
            background:#1E293B;
            border-radius:18px;
            padding:25px;
            text-align:center;
            border:1px solid #334155;
            box-shadow:0px 5px 18px rgba(0,0,0,.25);
        ">

        <div style="font-size:38px;">
        {emoji}
        </div>

        <h4 style="
            color:#94A3B8;
            margin-bottom:8px;
        ">
        {title}
        </h4>

        <h2 style="
            color:white;
            margin:0;
        ">
        {value}
        </h2>

        </div>
        """,
        unsafe_allow_html=True
    )