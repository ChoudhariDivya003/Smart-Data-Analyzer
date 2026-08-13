import streamlit as st
from io import BytesIO
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)

from utils.export import (
    dataframe_to_csv,
    dataframe_to_excel,
    statistics_to_csv,
    insights_to_txt
)

from utils.statistics import (
    get_descriptive_statistics
)

from utils.insights import (
    generate_all_insights
)


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Export | Smart Data Analyzer",
    page_icon="📄",
    layout="wide"
)


# =========================================================
# PDF REPORT GENERATOR
# =========================================================

def generate_pdf_report(df, statistics_df, insights):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=40,
        leftMargin=40,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=22,
        leading=28,
        spaceAfter=10
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        alignment=TA_CENTER,
        fontSize=10,
        textColor=colors.grey,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "Heading",
        parent=styles["Heading2"],
        fontSize=15,
        leading=20,
        spaceBefore=15,
        spaceAfter=10
    )

    normal_style = ParagraphStyle(
        "NormalText",
        parent=styles["Normal"],
        fontSize=10,
        leading=15
    )

    story = []

    # =====================================================
    # TITLE
    # =====================================================

    story.append(
        Paragraph(
            "Smart Data Analyzer",
            title_style
        )
    )

    story.append(
        Paragraph(
            "Automated Data Analysis Report",
            subtitle_style
        )
    )

    story.append(
        Paragraph(
            f"Generated on: "
            f"{datetime.now().strftime('%d-%m-%Y %H:%M')}",
            subtitle_style
        )
    )

    story.append(Spacer(1, 10))

    # =====================================================
    # DATASET INFORMATION
    # =====================================================

    story.append(
        Paragraph(
            "1. Dataset Information",
            heading_style
        )
    )

    total_rows = df.shape[0]
    total_columns = df.shape[1]
    missing_values = int(df.isnull().sum().sum())
    duplicate_rows = int(df.duplicated().sum())

    dataset_info = [
        ["Metric", "Value"],
        ["Total Rows", f"{total_rows:,}"],
        ["Total Columns", f"{total_columns:,}"],
        ["Missing Values", f"{missing_values:,}"],
        ["Duplicate Rows", f"{duplicate_rows:,}"],
    ]

    table = Table(
        dataset_info,
        colWidths=[3.2 * inch, 2.5 * inch]
    )

    table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#1f2937")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "BACKGROUND",
                (0, 1),
                (-1, -1),
                colors.whitesmoke
            ),
            (
                "PADDING",
                (0, 0),
                (-1, -1),
                7
            )
        ])
    )

    story.append(table)

    # =====================================================
    # DATA QUALITY
    # =====================================================

    story.append(
        Paragraph(
            "2. Data Quality",
            heading_style
        )
    )

    total_cells = total_rows * total_columns

    if total_cells > 0:
        completeness = (
            (total_cells - missing_values)
            / total_cells
        ) * 100
    else:
        completeness = 0

    duplicate_rate = (
        (duplicate_rows / total_rows) * 100
        if total_rows > 0
        else 0
    )

    quality_info = [
        ["Quality Metric", "Result"],
        [
            "Data Completeness",
            f"{completeness:.2f}%"
        ],
        [
            "Duplicate Rate",
            f"{duplicate_rate:.2f}%"
        ],
        [
            "Missing Values",
            f"{missing_values:,}"
        ],
        [
            "Duplicate Rows",
            f"{duplicate_rows:,}"
        ]
    ]

    quality_table = Table(
        quality_info,
        colWidths=[3.2 * inch, 2.5 * inch]
    )

    quality_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#1f2937")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.5,
                colors.grey
            ),
            (
                "PADDING",
                (0, 0),
                (-1, -1),
                7
            )
        ])
    )

    story.append(quality_table)

    # =====================================================
    # COLUMN INFORMATION
    # =====================================================

    story.append(
        Paragraph(
            "3. Column Information",
            heading_style
        )
    )

    column_info = [
        [
            "Column",
            "Data Type",
            "Missing",
            "Unique"
        ]
    ]

    for column in df.columns:

        column_info.append([
            str(column),
            str(df[column].dtype),
            str(df[column].isnull().sum()),
            str(df[column].nunique())
        ])

    column_table = Table(
        column_info,
        repeatRows=1,
        colWidths=[
            2.1 * inch,
            1.3 * inch,
            1.0 * inch,
            1.0 * inch
        ]
    )

    column_table.setStyle(
        TableStyle([
            (
                "BACKGROUND",
                (0, 0),
                (-1, 0),
                colors.HexColor("#1f2937")
            ),
            (
                "TEXTCOLOR",
                (0, 0),
                (-1, 0),
                colors.white
            ),
            (
                "FONTNAME",
                (0, 0),
                (-1, 0),
                "Helvetica-Bold"
            ),
            (
                "GRID",
                (0, 0),
                (-1, -1),
                0.4,
                colors.grey
            ),
            (
                "FONTSIZE",
                (0, 0),
                (-1, -1),
                8
            ),
            (
                "PADDING",
                (0, 0),
                (-1, -1),
                5
            )
        ])
    )

    story.append(column_table)

    # =====================================================
    # STATISTICAL ANALYSIS
    # =====================================================

    story.append(
        Paragraph(
            "4. Statistical Analysis",
            heading_style
        )
    )

    if statistics_df is not None and not statistics_df.empty:

        # Convert dataframe to table
        stats_data = [
            [str(col) for col in statistics_df.columns]
        ]

        for _, row in statistics_df.iterrows():

            stats_data.append([
                str(value)
                for value in row.tolist()
            ])

        stats_table = Table(
            stats_data,
            repeatRows=1
        )

        stats_table.setStyle(
            TableStyle([
                (
                    "BACKGROUND",
                    (0, 0),
                    (-1, 0),
                    colors.HexColor("#1f2937")
                ),
                (
                    "TEXTCOLOR",
                    (0, 0),
                    (-1, 0),
                    colors.white
                ),
                (
                    "FONTNAME",
                    (0, 0),
                    (-1, 0),
                    "Helvetica-Bold"
                ),
                (
                    "GRID",
                    (0, 0),
                    (-1, -1),
                    0.4,
                    colors.grey
                ),
                (
                    "FONTSIZE",
                    (0, 0),
                    (-1, -1),
                    7
                ),
                (
                    "PADDING",
                    (0, 0),
                    (-1, -1),
                    4
                )
            ])
        )

        story.append(stats_table)

    else:

        story.append(
            Paragraph(
                "No numerical columns are available "
                "for statistical analysis.",
                normal_style
            )
        )

    # =====================================================
    # BUSINESS INSIGHTS
    # =====================================================

    story.append(
        Paragraph(
            "5. Business Insights",
            heading_style
        )
    )

    if insights:

        for index, insight in enumerate(
            insights,
            start=1
        ):

            story.append(
                Paragraph(
                    f"{index}. {str(insight)}",
                    normal_style
                )
            )

            story.append(
                Spacer(1, 5)
            )

    else:

        story.append(
            Paragraph(
                "No business insights are currently available.",
                normal_style
            )
        )

    # =====================================================
    # FINAL NOTE
    # =====================================================

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            "Generated using Smart Data Analyzer.",
            subtitle_style
        )
    )

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()


# =========================================================
# DATASET CHECK
# =========================================================

if "cleaned_df" not in st.session_state:

    st.warning(
        "⚠️ Please upload a dataset before exporting."
    )

    st.stop()


df = st.session_state.cleaned_df


# =========================================================
# HEADER
# =========================================================

st.title("📄 Export & Reports")

st.markdown(
    """
    Download your cleaned dataset, statistical analysis,
    business insights, and complete analysis report.
    """
)


# =========================================================
# DATASET SUMMARY
# =========================================================

st.subheader("📊 Dataset Summary")

col1, col2, col3, col4 = st.columns(4)

with col1:

    st.metric(
        "Rows",
        f"{df.shape[0]:,}"
    )

with col2:

    st.metric(
        "Columns",
        df.shape[1]
    )

with col3:

    st.metric(
        "Missing Values",
        f"{df.isnull().sum().sum():,}"
    )

with col4:

    st.metric(
        "Duplicate Rows",
        f"{df.duplicated().sum():,}"
    )


st.divider()


# =========================================================
# CLEANED DATASET
# =========================================================

st.subheader("📥 Download Cleaned Dataset")

st.write(
    "Download the currently cleaned dataset."
)

csv_data = dataframe_to_csv(df)

excel_data = dataframe_to_excel(df)


col1, col2 = st.columns(2)

with col1:

    st.download_button(
        label="⬇️ Download Cleaned CSV",
        data=csv_data,
        file_name="cleaned_dataset.csv",
        mime="text/csv",
        use_container_width=True
    )

with col2:

    st.download_button(
        label="📊 Download Cleaned Excel",
        data=excel_data,
        file_name="cleaned_dataset.xlsx",
        mime=(
            "application/"
            "vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        ),
        use_container_width=True
    )


st.divider()


# =========================================================
# STATISTICS EXPORT
# =========================================================

st.subheader("📈 Export Statistical Analysis")

statistics_df = get_descriptive_statistics(df)

if statistics_df is not None and not statistics_df.empty:

    st.dataframe(
        statistics_df,
        use_container_width=True,
        hide_index=True
    )

    statistics_data = statistics_to_csv(
        statistics_df
    )

    st.download_button(
        label="⬇️ Download Statistics CSV",
        data=statistics_data,
        file_name="statistical_analysis.csv",
        mime="text/csv",
        use_container_width=True
    )

else:

    st.info(
        "No numerical columns are available "
        "for statistical analysis."
    )


st.divider()


# =========================================================
# BUSINESS INSIGHTS
# =========================================================

st.subheader("💡 Export Business Insights")

insights = generate_all_insights(df)

if insights:

    for insight in insights:

        st.markdown(
            f"- {insight}"
        )

    insights_data = insights_to_txt(
        insights
    )

    st.download_button(
        label="⬇️ Download Insights",
        data=insights_data,
        file_name="business_insights.txt",
        mime="text/plain",
        use_container_width=True
    )

else:

    st.info(
        "No insights are currently available."
    )


st.divider()


# =========================================================
# COMPLETE PDF REPORT
# =========================================================

st.subheader("📋 Complete Analysis Report")

st.markdown(
    """
    Generate a professional PDF report containing:

    - 📊 Dataset information
    - 📈 Statistical analysis
    - 🔍 Data quality information
    - 📋 Column information
    - 💡 Business insights
    """
)


if st.button(
    "📄 Generate PDF Report",
    use_container_width=True
):

    try:

        with st.spinner(
            "Generating your analysis report..."
        ):

            pdf_data = generate_pdf_report(
                df,
                statistics_df,
                insights
            )

        st.success(
            "✅ PDF report generated successfully!"
        )

        st.download_button(
            label="⬇️ Download Complete PDF Report",
            data=pdf_data,
            file_name="Smart_Data_Analyzer_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )

    except Exception as e:

        st.error(
            f"❌ Unable to generate PDF report: {e}"
        )