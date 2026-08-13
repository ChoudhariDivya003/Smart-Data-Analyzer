import pandas as pd
# import numpy as np


# =========================================================
# Dataset Quality Insights
# =========================================================

def generate_quality_insights(df):

    insights = []

    total_rows = len(df)
    total_columns = len(df.columns)

    missing_values = int(df.isnull().sum().sum())
    duplicate_rows = int(df.duplicated().sum())

    # Missing values
    if missing_values == 0:
        insights.append(
            "✅ The dataset contains no missing values."
        )
    else:
        missing_percentage = (
            missing_values /
            (total_rows * total_columns)
        ) * 100

        insights.append(
            f"⚠️ The dataset contains {missing_values:,} "
            f"missing values ({missing_percentage:.2f}% of all cells)."
        )

    # Duplicates
    if duplicate_rows == 0:
        insights.append(
            "✅ No duplicate rows were detected."
        )
    else:
        duplicate_percentage = (
            duplicate_rows / total_rows
        ) * 100

        insights.append(
            f"⚠️ {duplicate_rows:,} duplicate rows were detected "
            f"({duplicate_percentage:.2f}% of the dataset)."
        )

    # Dataset size
    insights.append(
        f"📊 The dataset contains {total_rows:,} rows "
        f"and {total_columns} columns."
    )

    return insights


# =========================================================
# Numerical Insights
# =========================================================

def generate_numeric_insights(df):

    insights = []

    numeric_columns = list(
        df.select_dtypes(include="number").columns
    )

    if not numeric_columns:
        return insights

    for column in numeric_columns:

        series = df[column].dropna()

        if series.empty:
            continue

        mean_value = series.mean()
        median_value = series.median()
        min_value = series.min()
        max_value = series.max()

        insights.append(
            f"📈 **{column}** has an average of "
            f"**{mean_value:,.2f}**, with values ranging from "
            f"**{min_value:,.2f}** to **{max_value:,.2f}**."
        )

        # Mean vs median
        if mean_value > median_value * 1.1:

            insights.append(
                f"📌 **{column}** appears to be positively skewed "
                f"because its mean is noticeably higher than its median."
            )

        elif median_value > mean_value * 1.1:

            insights.append(
                f"📌 **{column}** appears to be negatively skewed "
                f"because its median is noticeably higher than its mean."
            )

    return insights


# =========================================================
# Categorical Insights
# =========================================================

def generate_categorical_insights(df):

    insights = []

    categorical_columns = list(
        df.select_dtypes(
            include=["object", "category", "bool"]
        ).columns
    )

    for column in categorical_columns:

        series = df[column].dropna()

        if series.empty:
            continue

        value_counts = series.value_counts()

        if value_counts.empty:
            continue

        top_category = value_counts.index[0]
        top_count = value_counts.iloc[0]

        percentage = (
            top_count / len(series)
        ) * 100

        insights.append(
            f"🏆 **{column}**: **{top_category}** "
            f"is the most common category, representing "
            f"**{percentage:.2f}%** of non-missing records."
        )

    return insights


# =========================================================
# Correlation Insights
# =========================================================

def generate_correlation_insights(df):

    insights = []

    numeric_df = df.select_dtypes(
        include="number"
    )

    if numeric_df.shape[1] < 2:
        return insights

    correlation_matrix = numeric_df.corr()

    pairs = []

    columns = correlation_matrix.columns

    for i in range(len(columns)):

        for j in range(i + 1, len(columns)):

            col1 = columns[i]
            col2 = columns[j]

            correlation = correlation_matrix.loc[
                col1,
                col2
            ]

            if pd.notna(correlation):

                pairs.append(
                    (
                        col1,
                        col2,
                        correlation
                    )
                )

    if not pairs:
        return insights

    # Strongest positive/negative relationship
    strongest_pair = max(
        pairs,
        key=lambda x: abs(x[2])
    )

    col1, col2, correlation = strongest_pair

    if abs(correlation) >= 0.7:

        relationship = (
            "strong positive"
            if correlation > 0
            else "strong negative"
        )

        insights.append(
            f"🔗 **{col1}** and **{col2}** show a "
            f"**{relationship} correlation** "
            f"({correlation:.2f})."
        )

    elif abs(correlation) >= 0.4:

        relationship = (
            "moderate positive"
            if correlation > 0
            else "moderate negative"
        )

        insights.append(
            f"🔗 **{col1}** and **{col2}** show a "
            f"**{relationship} correlation** "
            f"({correlation:.2f})."
        )

    else:

        insights.append(
            f"🔗 The strongest relationship detected is between "
            f"**{col1}** and **{col2}**, with a correlation of "
            f"**{correlation:.2f}**."
        )

    return insights


# =========================================================
# Outlier Insights
# =========================================================

def generate_outlier_insights(df):

    insights = []

    numeric_columns = list(
        df.select_dtypes(include="number").columns
    )

    for column in numeric_columns:

        series = df[column].dropna()

        if len(series) < 4:
            continue

        q1 = series.quantile(0.25)
        q3 = series.quantile(0.75)

        iqr = q3 - q1

        if iqr == 0:
            continue

        lower_bound = q1 - 1.5 * iqr
        upper_bound = q3 + 1.5 * iqr

        outliers = series[
            (series < lower_bound) |
            (series > upper_bound)
        ]

        count = len(outliers)

        if count > 0:

            percentage = (
                count / len(series)
            ) * 100

            insights.append(
                f"🔎 **{column}** contains approximately "
                f"**{count:,} potential outliers** "
                f"({percentage:.2f}% of non-missing values)."
            )

    return insights


# =========================================================
# Generate All Insights
# =========================================================

def generate_all_insights(df):

    insights = []

    insights.extend(
        generate_quality_insights(df)
    )

    insights.extend(
        generate_numeric_insights(df)
    )

    insights.extend(
        generate_categorical_insights(df)
    )

    insights.extend(
        generate_correlation_insights(df)
    )

    insights.extend(
        generate_outlier_insights(df)
    )

    return insights