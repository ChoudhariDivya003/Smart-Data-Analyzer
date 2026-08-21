"""File uploader with a two-layer restriction.

LAYER 1 — the OS file dialog
    st.file_uploader(type=[...]) writes an `accept` attribute
    onto the underlying <input type="file">. Windows reads it
    and shows only matching files, which is why the dialog
    already lists Excel and CSV only.

    This layer is a filter, not a lock. Every browser lets the
    user switch the dialog's type dropdown from "Custom Files"
    back to "All Files" and pick anything. No web app can
    remove that option — it belongs to the operating system.

LAYER 2 — validation after upload
    So the extension is checked again here, on arrival, and
    anything unexpected is rejected with a clear message
    before it ever reaches pandas. That is the layer that
    actually enforces the rule.
"""

import os

import streamlit as st


ALLOWED = {".csv", ".xlsx", ".xls"}

# Listed without dots — Streamlit adds them, and also maps
# each one to its MIME type in the accept attribute.
UPLOAD_TYPES = ["csv", "xlsx", "xls"]


def upload_box():
    """Render the uploader and return a validated file, or None."""

    uploaded_file = st.file_uploader(
        "Upload dataset",
        type=UPLOAD_TYPES,
        accept_multiple_files=False,
        label_visibility="collapsed",
        help="Spreadsheet files only — CSV, XLSX or XLS, up to 200MB",
    )

    if uploaded_file is None:
        return None

    extension = os.path.splitext(uploaded_file.name)[1].lower()

    if extension not in ALLOWED:

        st.error(
            f"**{uploaded_file.name}** is not a spreadsheet. "
            "Upload a CSV, XLSX or XLS file instead."
        )

        return None

    if uploaded_file.size == 0:

        st.error(
            f"**{uploaded_file.name}** is empty. "
            "Upload a file that contains data."
        )

        return None

    return uploaded_file
