import pandas as pd


# ---------------------------------------------------
# Missing Value Analysis
# ---------------------------------------------------

def get_missing_values(df):
    """
    Returns missing values for every column.
    """

    missing = df.isnull().sum().reset_index()
    missing.columns = ["Column", "Missing Values"]

    return missing


# ---------------------------------------------------
# Fill Missing Values
# ---------------------------------------------------

def fill_missing_values(df, column, method, custom_value=None):
    """
    Fill missing values for a selected column.
    """

    cleaned_df = df.copy()

    if column not in cleaned_df.columns:
        return cleaned_df

    if method == "Mean":

        cleaned_df[column] = cleaned_df[column].fillna(
            cleaned_df[column].mean()
        )

    elif method == "Median":

        cleaned_df[column] = cleaned_df[column].fillna(
            cleaned_df[column].median()
        )

    elif method == "Mode":

        cleaned_df[column] = cleaned_df[column].fillna(
            cleaned_df[column].mode()[0]
        )

    elif method == "Custom":

        cleaned_df[column] = cleaned_df[column].fillna(
            custom_value
        )

    return cleaned_df


# ---------------------------------------------------
# Remove Duplicate Rows
# ---------------------------------------------------

def remove_duplicates(df):

    before = len(df)

    cleaned_df = df.drop_duplicates()

    after = len(cleaned_df)

    removed = before - after

    return cleaned_df, before, after, removed


# ---------------------------------------------------
# Drop Columns
# ---------------------------------------------------

def drop_columns(df, columns):

    cleaned_df = df.copy()

    cleaned_df = cleaned_df.drop(columns=columns)

    return cleaned_df


# ---------------------------------------------------
# Rename Column
# ---------------------------------------------------

def rename_column(df, old_name, new_name):

    cleaned_df = df.copy()

    cleaned_df.rename(
        columns={old_name: new_name},
        inplace=True
    )

    return cleaned_df


# ---------------------------------------------------
# Convert Datatype
# ---------------------------------------------------

def change_dtype(df, column, dtype):

    cleaned_df = df.copy()

    if dtype == "Integer":

        cleaned_df[column] = cleaned_df[column].astype("int")

    elif dtype == "Float":

        cleaned_df[column] = cleaned_df[column].astype("float")

    elif dtype == "String":

        cleaned_df[column] = cleaned_df[column].astype("string")

    elif dtype == "Datetime":

        cleaned_df[column] = pd.to_datetime(cleaned_df[column])

    return cleaned_df


# ---------------------------------------------------
# Download CSV
# ---------------------------------------------------

def dataframe_to_csv(df):

    return df.to_csv(index=False).encode("utf-8")