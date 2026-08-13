import streamlit as st


def preview_table(df):

    st.markdown("## 📄 Dataset Preview")

    st.dataframe(
        df.head(10),
        use_container_width=True,
        hide_index=True,
        height=380
    )