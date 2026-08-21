<div align="center">

<img src="assets/logo.png" width="110" alt="Smart Data Analyzer logo">

# Smart Data Analyzer

**Upload a spreadsheet. Get a full profile, cleaning tools, charts and an exportable report.**

[![Live App](https://img.shields.io/badge/Live%20App-smart--data--analyzer--divya-2878BD?style=for-the-badge&logo=streamlit&logoColor=white)](https://smart-data-analyzer-divya.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.59-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-3.0-150458?style=flat-square&logo=pandas&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-6.9-3F4F75?style=flat-square&logo=plotly&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-FCB714?style=flat-square)

</div>

---

## Live demo

**→ [smart-data-analyzer-divya.streamlit.app](https://smart-data-analyzer-divya.streamlit.app/)**

No signup, no setup. Upload a CSV or Excel file and the full workflow is available immediately.

![Home page](screenshots/home.png)

---

## What it does

Exploratory data analysis usually means the same twenty minutes of pandas boilerplate on every new dataset — check the shape, count the nulls, look for duplicates, plot a few distributions, write it up. Smart Data Analyzer does that pass automatically and leaves you to the interesting part.

The workflow runs in one direction:

```
Upload  →  Clean  →  Analyze  →  Visualize  →  Insights  →  Export
```

Each stage passes its result to the next through Streamlit session state, so the cleaned dataset is what gets analyzed, and the analyzed dataset is what gets exported.

---

## Features

### Upload
Accepts CSV, XLSX and XLS. The extension is validated twice — once by the file dialog filter, once server-side on arrival — so unsupported formats fail with a clear message rather than a blank page. Column types are inferred on load and the dataset is previewed immediately.

### Cleaning
Fill missing values by mean, median or mode. Detect and remove duplicate rows. Drop or rename columns. Convert column data types. Reset to the original at any point.

### Statistics
Summary tables for every column: mean, median, min, max, standard deviation, variance, skewness and kurtosis for numeric fields; value counts and cardinality for categorical ones. Correlation matrix rendered as a diverging heatmap.

### Dashboard
A consolidated view of dataset health, key distributions and quick visualizations in a single scroll.

### Visualization
Bar, line, scatter, box, pie, histogram and correlation heatmaps, built with Plotly and themed to match the application. Axis and series selection is driven by the actual columns in the uploaded file.

### Insights
Plain-language findings generated from the data — distribution shape, outlier counts, strong correlations, missing-value concentration and data-quality flags.

### Export
Cleaned dataset as CSV or Excel, a statistics workbook, an insights summary, and a formatted PDF analysis report generated with ReportLab.

---

## Screenshots

| Upload | Cleaning |
|:---:|:---:|
| ![Upload](screenshots/upload.png) | ![Cleaning](screenshots/cleaning.png) |

| Statistics | Dashboard |
|:---:|:---:|
| ![Statistics](screenshots/statistics.png) | ![Dashboard](screenshots/dashboard.png) |

| Visualization | Insights |
|:---:|:---:|
| ![Visualization](screenshots/visualization.png) | ![Insights](screenshots/insights.png) |

**Export & Reports**

![Export](screenshots/export.png)

---

## Tech stack

| Layer | Tools |
|---|---|
| Interface | Streamlit 1.59, custom CSS theme |
| Data | pandas 3.0, NumPy 2.5 |
| Charts | Plotly 6.9, Matplotlib, Seaborn |
| Statistics | statsmodels |
| File I/O | openpyxl (Excel), ReportLab (PDF) |
| Deployment | Streamlit Community Cloud |

---

## Project structure

```
Smart-Data-Analyzer/
├── .streamlit/
│   └── config.toml          # native theme tokens
├── app.py                   # entry point, navigation, home page
├── assets/                  # logo and favicon
├── components/
│   ├── brand.py             # logo, hero, feature and step cards
│   ├── headers.py           # page headers and footer
│   ├── metric_cards.py      # metric readouts
│   ├── tables.py            # dataframe preview
│   └── uploader.py          # file input with validation
├── pages/
│   ├── Upload.py
│   ├── Cleaning.py
│   ├── Statistics.py
│   ├── Dashboard.py
│   ├── Visualization.py
│   ├── Insights.py
│   └── Export.py
├── styles/
│   └── style.css            # full theme stylesheet
├── utils/
│   ├── charts.py            # Plotly chart builders
│   ├── cleaning.py          # cleaning operations
│   ├── export.py            # CSV, Excel and PDF export
│   ├── file_handler.py      # loading and validation
│   ├── insights.py          # automated insight generation
│   ├── statistics.py        # summary statistics
│   └── theme.py             # chart theme, colour palette
├── screenshots/
└── requirements.txt
```

---

## Run it locally

**Requirements:** Python 3.12 or newer.

```bash
git clone https://github.com/ChoudhariDivya003/Smart-Data-Analyzer.git
cd Smart-Data-Analyzer
```

Create and activate a virtual environment:

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS / Linux
python3 -m venv venv
source venv/bin/activate
```

Install dependencies and run:

```bash
pip install -r requirements.txt
streamlit run app.py
```

The app opens at `http://localhost:8501`.

> **Note:** activate the virtual environment before running. Without it, `streamlit` resolves to a global install that may not have `openpyxl`, and Excel uploads will fail silently.

---

## Design notes

The interface uses a deep-navy palette (`#040A15` canvas, `#2878BD` primary) with a full accent range so that charts, alerts and metric cards carry meaning through colour rather than decoration. Metric card tones are assigned semantically — missing-value counts render gold, duplicates render coral, dimensions render blue.

Typography is the IBM Plex superfamily across three roles: Plex Serif for headings, Plex Sans for body text, and Plex Mono for every numeral so that figures align in columns.

Chart themes live in `utils/theme.py` rather than inline, registered as a Plotly template and set as the global default, so every figure inherits the palette without per-chart configuration.

---

## Author

**Divya Choudhari**

[GitHub](https://github.com/ChoudhariDivya003)

---

## License

Released under the MIT License. See [LICENSE](LICENSE) for details.
