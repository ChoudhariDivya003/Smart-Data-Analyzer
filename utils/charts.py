import pandas as pd
import plotly.express as px


# =========================================================
# Column Helpers
# =========================================================

def get_numeric_columns(df):
    """Return numerical columns."""

    return list(
        df.select_dtypes(include="number").columns
    )


def get_categorical_columns(df):
    """Return categorical columns."""

    return list(
        df.select_dtypes(
            include=["object", "category", "bool"]
        ).columns
    )


# =========================================================
# Bar Chart
# =========================================================

def create_bar_chart(df, x_column, y_column):

    data = df[[x_column, y_column]].dropna()

    grouped_df = (
        data.groupby(x_column, as_index=False)[y_column]
        .sum()
        .sort_values(
            by=y_column,
            ascending=False
        )
    )

    fig = px.bar(
        grouped_df,
        x=x_column,
        y=y_column,
        title=f"{y_column} by {x_column}",
        text_auto=True
    )

    fig.update_layout(
        xaxis_title=x_column,
        yaxis_title=y_column
    )

    return fig


# =========================================================
# Line Chart
# =========================================================

def create_line_chart(df, x_column, y_column):

    data = df[[x_column, y_column]].dropna()

    # If X is numeric/date, sorting makes the line meaningful.
    # If X is categorical, preserve the grouped order.
    if pd.api.types.is_numeric_dtype(data[x_column]):
        data = data.sort_values(x_column)

    elif pd.api.types.is_datetime64_any_dtype(data[x_column]):
        data = data.sort_values(x_column)

    grouped_df = (
        data.groupby(
            x_column,
            as_index=False
        )[y_column]
        .sum()
    )

    if pd.api.types.is_numeric_dtype(grouped_df[x_column]):
        grouped_df = grouped_df.sort_values(x_column)

    elif pd.api.types.is_datetime64_any_dtype(
        grouped_df[x_column]
    ):
        grouped_df = grouped_df.sort_values(x_column)

    fig = px.line(
        grouped_df,
        x=x_column,
        y=y_column,
        markers=True,
        title=f"{y_column} Trend"
    )

    fig.update_layout(
        xaxis_title=x_column,
        yaxis_title=y_column
    )

    return fig


# =========================================================
# Pie Chart
# =========================================================

def create_pie_chart(df, column):

    data = df[column].fillna("Missing")

    value_counts = (
        data.value_counts()
        .reset_index()
    )

    value_counts.columns = [
        column,
        "Count"
    ]

    fig = px.pie(
        value_counts,
        names=column,
        values="Count",
        title=f"{column} Distribution",
        hole=0.35
    )

    return fig


# =========================================================
# Histogram
# =========================================================

def create_histogram(df, column):

    data = df[[column]].dropna()

    fig = px.histogram(
        data,
        x=column,
        title=f"{column} Distribution",
        marginal="box"
    )

    return fig


# =========================================================
# Scatter Plot
# =========================================================

def create_scatter_plot(
    df,
    x_column,
    y_column
):

    data = df[
        [x_column, y_column]
    ].dropna()

    # Make sure both columns are numeric
    data[x_column] = pd.to_numeric(
        data[x_column],
        errors="coerce"
    )

    data[y_column] = pd.to_numeric(
        data[y_column],
        errors="coerce"
    )

    data = data.dropna()

    if data.empty:

        return None

    fig = px.scatter(
        data,
        x=x_column,
        y=y_column,
        title=f"{y_column} vs {x_column}",
        trendline="ols"
    )

    fig.update_layout(
        xaxis_title=x_column,
        yaxis_title=y_column
    )

    return fig


# =========================================================
# Box Plot
# =========================================================

def create_box_plot(
    df,
    x_column,
    y_column
):

    data = df[
        [x_column, y_column]
    ].dropna()

    fig = px.box(
        data,
        x=x_column,
        y=y_column,
        title=f"{y_column} Distribution by {x_column}"
    )

    return fig


# =========================================================
# Count Plot
# =========================================================

def create_count_plot(df, column):

    data = df[column].fillna("Missing")

    count_df = (
        data.value_counts()
        .reset_index()
    )

    count_df.columns = [
        column,
        "Count"
    ]

    fig = px.bar(
        count_df,
        x=column,
        y="Count",
        title=f"{column} Frequency",
        text_auto=True
    )

    return fig


# =========================================================
# Heatmap
# =========================================================

def create_heatmap(df):

    numeric_df = df.select_dtypes(
        include="number"
    )

    if numeric_df.shape[1] < 2:

        return None

    correlation = numeric_df.corr()

    fig = px.imshow(
        correlation,
        text_auto=".2f",
        aspect="auto",
        title="Correlation Heatmap"
    )

    return fig


# =========================================================
# Main Chart Generator
# =========================================================

def generate_chart(
    df,
    chart_type,
    x_column=None,
    y_column=None
):

    if chart_type == "Bar Chart":

        return create_bar_chart(
            df,
            x_column,
            y_column
        )

    elif chart_type == "Line Chart":

        return create_line_chart(
            df,
            x_column,
            y_column
        )

    elif chart_type == "Pie Chart":

        return create_pie_chart(
            df,
            x_column
        )

    elif chart_type == "Histogram":

        return create_histogram(
            df,
            x_column
        )

    elif chart_type == "Scatter Plot":

        return create_scatter_plot(
            df,
            x_column,
            y_column
        )

    elif chart_type == "Box Plot":

        return create_box_plot(
            df,
            x_column,
            y_column
        )

    elif chart_type == "Count Plot":

        return create_count_plot(
            df,
            x_column
        )

    elif chart_type == "Heatmap":

        return create_heatmap(df)

    return None