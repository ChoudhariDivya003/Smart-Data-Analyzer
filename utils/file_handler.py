import pandas as pd
import streamlit as st


def load_file(uploaded_file):

    try:

        if uploaded_file.name.endswith(".csv"):

            df = pd.read_csv(uploaded_file)

        elif uploaded_file.name.endswith(".xlsx"):

            df = pd.read_excel(uploaded_file)

        else:

            st.error("Unsupported File Format")

            return None

        return df

    except Exception as e:

        st.error(e)

        return None


def dataset_info(df):

    memory = df.memory_usage(deep=True).sum()

    if memory < 1024 * 1024:

        memory_display = f"{round(memory/1024,2)} KB"

    else:

        memory_display = f"{round(memory/(1024*1024),2)} MB"

    return {

        "Rows": df.shape[0],

        "Columns": df.shape[1],

        "Missing Values": int(df.isnull().sum().sum()),

        "Duplicate Rows": int(df.duplicated().sum()),

        "Memory Usage (MB)": memory_display

    }