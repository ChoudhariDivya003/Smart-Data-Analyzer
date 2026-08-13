import streamlit as st

from utils.cleaning import (
    get_missing_values,
    fill_missing_values,
    remove_duplicates,
    drop_columns,
    rename_column,
    change_dtype,
    dataframe_to_csv
)

# ---------------------------------------------------
# Page Config
# ---------------------------------------------------

st.set_page_config(
    page_title="Data Cleaning",
    page_icon="🧹",
    layout="wide"
)

# ---------------------------------------------------
# Check Dataset
# ---------------------------------------------------

if "cleaned_df" not in st.session_state:
    st.warning("⚠ Please upload a dataset first.")
    st.stop()

df = st.session_state.cleaned_df

# ---------------------------------------------------
# Reset Button
# ---------------------------------------------------

col1, col2 = st.columns([8,2])

with col1:
    st.title("🧹 Data Cleaning Dashboard")

with col2:
    if st.button("🔄 Reset Dataset", use_container_width=True):
        st.session_state.cleaned_df = st.session_state.original_df.copy()
        st.success("Dataset restored successfully.")
        st.rerun()

df = st.session_state.cleaned_df

# ---------------------------------------------------
# Dataset Summary
# ---------------------------------------------------

st.subheader("📊 Dataset Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Rows", df.shape[0])
c2.metric("Columns", df.shape[1])
c3.metric("Missing Values", int(df.isnull().sum().sum()))
c4.metric("Duplicate Rows", int(df.duplicated().sum()))

st.divider()

# ---------------------------------------------------
# Missing Value Analysis
# ---------------------------------------------------

st.subheader("🔍 Missing Value Analysis")

missing_df = get_missing_values(df)

st.dataframe(
    missing_df,
    use_container_width=True,
    hide_index=True
)

st.divider()

# ---------------------------------------------------
# Fill Missing Values
# ---------------------------------------------------

st.subheader("🩹 Fill Missing Values")

numeric_columns = list(df.select_dtypes(include="number").columns)

if numeric_columns:

    col1, col2 = st.columns(2)

    with col1:
        selected_column = st.selectbox(
            "Select Numeric Column",
            numeric_columns
        )

    with col2:
        method = st.selectbox(
            "Method",
            ["Mean", "Median", "Mode", "Custom"]
        )

    custom_value = None

    if method == "Custom":
        custom_value = st.text_input("Custom Value")

    if st.button("Apply Missing Value Treatment"):

        st.session_state.cleaned_df = fill_missing_values(
            df,
            selected_column,
            method,
            custom_value
        )

        st.success("Missing values updated successfully.")

        st.rerun()

else:

    st.info("No numeric columns available.")

st.divider()

# ---------------------------------------------------
# Remove Duplicates
# ---------------------------------------------------

st.subheader("🧹 Remove Duplicate Rows")

duplicates = int(df.duplicated().sum())

st.write(f"Duplicate Rows Found : **{duplicates}**")

if st.button("Remove Duplicate Rows"):

    cleaned_df, before, after, removed = remove_duplicates(df)

    st.session_state.cleaned_df = cleaned_df

    st.success(
        f"{removed} duplicate rows removed "
        f"({before} → {after})"
    )

    st.rerun()

st.divider()

# ---------------------------------------------------
# Drop Columns
# ---------------------------------------------------

st.subheader("🗑 Drop Columns")

columns_to_drop = st.multiselect(
    "Select Columns",
    df.columns
)

if st.button("Drop Selected Columns"):

    if columns_to_drop:

        st.session_state.cleaned_df = drop_columns(
            df,
            columns_to_drop
        )

        st.success("Columns dropped successfully.")

        st.rerun()

st.divider()

# ---------------------------------------------------
# Rename Column
# ---------------------------------------------------

st.subheader("✏ Rename Column")

col1, col2 = st.columns(2)

with col1:

    old_name = st.selectbox(
        "Select Column",
        df.columns
    )

with col2:

    new_name = st.text_input(
        "New Column Name"
    )

if st.button("Rename Column"):

    if new_name.strip():

        st.session_state.cleaned_df = rename_column(
            df,
            old_name,
            new_name
        )

        st.success("Column renamed successfully.")

        st.rerun()

st.divider()

# ---------------------------------------------------
# Convert Datatype
# ---------------------------------------------------

st.subheader("🔄 Convert Data Type")

col1, col2 = st.columns(2)

with col1:

    dtype_column = st.selectbox(
        "Column",
        df.columns
    )

with col2:

    dtype = st.selectbox(
        "Data Type",
        [
            "Integer",
            "Float",
            "String",
            "Datetime"
        ]
    )

if st.button("Convert Data Type"):

    try:

        st.session_state.cleaned_df = change_dtype(
            df,
            dtype_column,
            dtype
        )

        st.success("Data type converted successfully.")

        st.rerun()

    except Exception as e:

        st.error(str(e))

st.divider()

# ---------------------------------------------------
# Cleaned Dataset Preview
# ---------------------------------------------------

st.subheader("📄 Cleaned Dataset Preview")

st.dataframe(
    st.session_state.cleaned_df,
    use_container_width=True,
    hide_index=True,
    height=400
)

st.divider()

# ---------------------------------------------------
# Download Dataset
# ---------------------------------------------------

st.subheader("⬇ Download Cleaned Dataset")

csv = dataframe_to_csv(
    st.session_state.cleaned_df
)

st.download_button(
    "📥 Download CSV",
    csv,
    "cleaned_dataset.csv",
    "text/csv",
    use_container_width=True
)

