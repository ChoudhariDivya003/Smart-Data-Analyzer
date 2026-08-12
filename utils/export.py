import pandas as pd
import io


# =========================================================
# CSV Export
# =========================================================

def dataframe_to_csv(df):
    """
    Convert DataFrame to CSV bytes.
    """

    return df.to_csv(index=False).encode("utf-8")


# =========================================================
# Excel Export
# =========================================================

def dataframe_to_excel(df):
    """
    Convert DataFrame to Excel bytes.
    """

    output = io.BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        df.to_excel(
            writer,
            index=False,
            sheet_name="Cleaned Data"
        )

    return output.getvalue()


# =========================================================
# Statistics Export
# =========================================================

def statistics_to_csv(statistics_df):
    """
    Convert statistics DataFrame to CSV bytes.
    """

    return statistics_df.to_csv(
        index=False
    ).encode("utf-8")


# =========================================================
# Insights Export
# =========================================================

def insights_to_txt(insights):
    """
    Convert insights list to text bytes.
    """

    text = "SMART DATA ANALYZER - BUSINESS INSIGHTS\n"
    text += "=" * 50
    text += "\n\n"

    for index, insight in enumerate(
        insights,
        start=1
    ):

        # Remove Markdown formatting
        clean_insight = (
            insight
            .replace("**", "")
            .replace("`", "")
        )

        text += f"{index}. {clean_insight}\n\n"

    return text.encode("utf-8")