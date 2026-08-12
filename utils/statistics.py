import pandas as pd


# =========================================================
# Dataset Overview
# =========================================================

def get_dataset_summary(df):
    """
    Returns basic information about the dataset.
    """

    summary = {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Numeric Columns": len(
            df.select_dtypes(include="number").columns
        ),
        "Categorical Columns": len(
            df.select_dtypes(include=["object", "category"]).columns
        ),
        "Missing Values": int(
            df.isnull().sum().sum()
        ),
        "Duplicate Rows": int(
            df.duplicated().sum()
        )
    }

    return summary


# =========================================================
# Descriptive Statistics
# =========================================================

def get_descriptive_statistics(df):
    """
    Returns descriptive statistics for numerical columns.
    """

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.empty:
        return pd.DataFrame()

    statistics = numeric_df.describe().T

    statistics["median"] = numeric_df.median()

    statistics["variance"] = numeric_df.var()

    statistics["skewness"] = numeric_df.skew()

    statistics["kurtosis"] = numeric_df.kurtosis()

    return statistics.reset_index().rename(
        columns={"index": "Column"}
    )


# =========================================================
# Missing Value Statistics
# =========================================================

def get_missing_value_statistics(df):
    """
    Returns missing value count and percentage
    for each column.
    """

    missing_count = df.isnull().sum()

    missing_percentage = (
        missing_count / len(df) * 100
        if len(df) > 0
        else 0
    )

    result = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": missing_count.values,
        "Missing %": missing_percentage.values
    })

    return result.sort_values(
        by="Missing Values",
        ascending=False
    ).reset_index(drop=True)


# =========================================================
# Unique Value Statistics
# =========================================================

def get_unique_value_statistics(df):
    """
    Returns unique and duplicate value information
    for each column.
    """

    result = pd.DataFrame({
        "Column": df.columns,
        "Unique Values": [
            df[column].nunique(dropna=True)
            for column in df.columns
        ],
        "Missing Values": [
            df[column].isnull().sum()
            for column in df.columns
        ]
    })

    return result


# =========================================================
# Numeric Columns
# =========================================================

def get_numeric_columns(df):
    """
    Returns numerical column names.
    """

    return list(
        df.select_dtypes(include="number").columns
    )


# =========================================================
# Categorical Columns
# =========================================================

def get_categorical_columns(df):
    """
    Returns categorical column names.
    """

    return list(
        df.select_dtypes(
            include=["object", "category"]
        ).columns
    )


# =========================================================
# Correlation Matrix
# =========================================================

def get_correlation_matrix(df):
    """
    Returns correlation matrix for numerical columns.
    """

    numeric_df = df.select_dtypes(include="number")

    if numeric_df.shape[1] < 2:
        return pd.DataFrame()

    return numeric_df.corr()


# =========================================================
# Value Counts
# =========================================================

def get_value_counts(df, column):
    """
    Returns frequency distribution for a selected column.
    """

    if column not in df.columns:
        return pd.DataFrame()

    result = (
        df[column]
        .value_counts(dropna=False)
        .reset_index()
    )

    result.columns = [
        column,
        "Count"
    ]

    return result