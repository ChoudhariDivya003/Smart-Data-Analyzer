"""Dataset loading with explicit format handling.

The uploader restricts which files the OS dialog offers. This
module is the backstop: it re-checks the extension on arrival,
because the dialog's filter can always be overridden by the
user switching to "All Files".
"""

import os

import pandas as pd
import streamlit as st


ALLOWED = {".csv", ".xlsx", ".xls"}


def load_file(uploaded_file):
    """Read an uploaded spreadsheet into a DataFrame, or None."""

    extension = os.path.splitext(uploaded_file.name)[1].lower()

    if extension not in ALLOWED:

        st.error(
            f"**{uploaded_file.name}** is not a spreadsheet. "
            "Upload a CSV, XLSX or XLS file instead."
        )

        return None

    try:

        if extension == ".csv":
            frame = pd.read_csv(uploaded_file)

        elif extension == ".xlsx":
            frame = pd.read_excel(uploaded_file, engine="openpyxl")

        else:
            frame = pd.read_excel(uploaded_file)

    except ImportError:

        st.error(
            "Excel support is missing. Activate your venv and "
            "run: pip install openpyxl"
        )

        return None

    except pd.errors.EmptyDataError:

        st.error(
            f"**{uploaded_file.name}** contains no data."
        )

        return None

    except Exception as error:

        st.error(f"Could not read the file: {error}")

        return None

    if frame.empty:

        st.warning(
            f"**{uploaded_file.name}** loaded, but it has no "
            "rows to analyze."
        )

        return None

    return frame


def dataset_info(df):
    """Headline numbers for the overview cards."""

    memory = df.memory_usage(deep=True).sum()

    if memory < 1024 * 1024:
        memory_display = f"{round(memory / 1024, 2)} KB"
    else:
        memory_display = f"{round(memory / (1024 * 1024), 2)} MB"

    return {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values": int(df.isnull().sum().sum()),
        "Duplicate Rows": int(df.duplicated().sum()),
        "Memory Usage (MB)": memory_display,
    }
