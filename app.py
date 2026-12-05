
import streamlit as st
import pandas as pd
from pathlib import Path

# ----------------------------------
# PROJECT PATHS
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

UNCLEAN_FILE = DATA_DIR / "unclean_sales_data.csv"
CLEANED_FILE = OUTPUT_DIR / "cleaned_sales_data.csv"
EXCEL_FILE = OUTPUT_DIR / "data_cleaning_report.xlsx"

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Data Cleaning & Reporting Automation",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ----------------------------------
# CUSTOM NAVY BLUE THEME
# ----------------------------------

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F4F7FB;
    color: #263445;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #17365D;
}

[data-testid="stSidebar"] * {
    color: #FFFFFF;
}

/* Sidebar radio navigation */
[data-testid="stSidebar"] [role="radiogroup"] label {
    background-color: transparent;
    border-radius: 8px;
    padding: 9px;
}

/* Main headings */
h1, h2, h3 {
    color: #17365D !important;
    font-weight: 700;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background-color: #FFFFFF;
    border: 1px solid #DCE5F0;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0 2px 6px rgba(23, 54, 93, 0.05);
}

div[data-testid="stMetricLabel"] {
    color: #64748B;
}

div[data-testid="stMetricValue"] {
    color: #17365D;
    font-weight: 700;
}

/* Buttons */
.stDownloadButton button,
.stButton button {
    background-color: #17365D;
    color: #FFFFFF;
    border: none;
    border-radius: 8px;
    padding: 10px 18px;
    font-weight: 600;
}

.stDownloadButton button:hover,
.stButton button:hover {
    background-color: #244F80;
    color: #FFFFFF;
}

/* Dataframes */
[data-testid="stDataFrame"] {
    border: 1px solid #DCE5F0;
    border-radius: 10px;
}

/* Dividers */
hr {
    border-color: #DCE5F0;
}

/* Information text */
.subtitle {
    color: #64748B;
    font-size: 15px;
}

</style>
""", unsafe_allow_html=True)

# ----------------------------------
# LOAD DATA
# ----------------------------------

@st.cache_data
def load_data():
    unclean = pd.read_csv(UNCLEAN_FILE)
    cleaned = pd.read_csv(CLEANED_FILE)
    return unclean, cleaned

try:
    unclean_df, cleaned_df = load_data()
except FileNotFoundError as error:
    st.error(f"Required project file not found: {error}")
    st.stop()

# ----------------------------------
# CALCULATE METRICS
# ----------------------------------

records_before = len(unclean_df)
records_after = len(cleaned_df)

missing_before = int(unclean_df.isnull().sum().sum())
missing_after = int(cleaned_df.isnull().sum().sum())

duplicates_before = int(unclean_df.duplicated().sum())
duplicates_after = int(cleaned_df.duplicated().sum())

# ----------------------------------
# SIDEBAR
# ----------------------------------

st.sidebar.title("DATA REPORTING")
st.sidebar.caption("CLEANING & AUTOMATION SYSTEM")

st.sidebar.divider()

st.sidebar.markdown("### NAVIGATION")

page = st.sidebar.radio(
    "Select a page",
    [
        "Overview",
        "Data Cleaning",
        "Reports & Visualizations",
        "Download Reports"
    ],
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.markdown("### TECHNOLOGY STACK")

st.sidebar.markdown("""
- Python
- Pandas
- NumPy
- OpenPyXL
- Matplotlib
- Streamlit
""")

st.sidebar.divider()

st.sidebar.caption("Data Cleaning & Reporting Automation")
st.sidebar.caption("Internship Project")

# ----------------------------------
# OVERVIEW PAGE
# ----------------------------------

if page == "Overview":

    st.title("Data Cleaning Dashboard")

    st.markdown(
        '<p class="subtitle">Automated Data Quality Analysis and Reporting</p>',
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Original Records", records_before)
    col2.metric("Cleaned Records", records_after)
    col3.metric("Missing Values Fixed", missing_before - missing_after)
    col4.metric("Duplicates Removed", duplicates_before - duplicates_after)

    st.divider()

    st.subheader("Project Overview")

    st.write(
        "This project automates data preprocessing, quality checking, "
        "data cleaning, visualization and Excel report generation "
        "using Python."
    )

    st.subheader("Cleaning Performance")

    performance = pd.DataFrame({
        "Metric": [
            "Missing Values",
            "Duplicate Records",
            "Total Records"
        ],
        "Before Cleaning": [
            missing_before,
            duplicates_before,
            records_before
        ],
        "After Cleaning": [
            missing_after,
            duplicates_after,
            records_after
        ]
    })

    st.dataframe(
        performance,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Cleaned Dataset Preview")

    st.dataframe(
        cleaned_df.head(10),
        use_container_width=True,
        hide_index=True
    )

# ----------------------------------
# DATA CLEANING PAGE
# ----------------------------------

elif page == "Data Cleaning":

    st.title("Data Cleaning Analysis")

    st.markdown(
        '<p class="subtitle">Data quality checks and preprocessing results</p>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Before Cleaning")
        st.metric("Missing Values", missing_before)
        st.metric("Duplicate Rows", duplicates_before)
        st.metric("Total Records", records_before)

    with col2:
        st.subheader("After Cleaning")
        st.metric("Missing Values", missing_after)
        st.metric("Duplicate Rows", duplicates_after)
        st.metric("Total Records", records_after)

    st.divider()

    st.subheader("Missing Values by Column")

    missing_details = pd.DataFrame({
        "Column": unclean_df.columns,
        "Missing Values": unclean_df.isnull().sum().values
    })

    st.dataframe(
        missing_details,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Cleaning Techniques Used")

    st.markdown("""
    1. **Missing numerical values:** Median replacement.
    2. **Missing text values:** Mode replacement.
    3. **Duplicate records:** Duplicate removal.
    4. **Inconsistent text:** Whitespace and capitalization standardization.
    5. **Date values:** Date format conversion.
    """)

# ----------------------------------
# REPORTS & VISUALIZATIONS PAGE
# ----------------------------------

elif page == "Reports & Visualizations":

    st.title("Reports & Visualizations")

    st.markdown(
        '<p class="subtitle">Visual comparison of data quality before and after cleaning</p>',
        unsafe_allow_html=True
    )

    charts = [
        (
            "Missing Values Comparison",
            "missing_values_comparison.png"
        ),
        (
            "Duplicate Records Comparison",
            "duplicate_records_comparison.png"
        ),
        (
            "Dataset Size Comparison",
            "dataset_size_comparison.png"
        )
    ]

    for title, filename in charts:

        chart_path = OUTPUT_DIR / filename

        st.subheader(title)

        if chart_path.exists():
            st.image(
                str(chart_path),
                use_container_width=True
            )
        else:
            st.warning(f"Chart not found: {filename}")

        st.divider()

# ----------------------------------
# DOWNLOAD REPORTS PAGE
# ----------------------------------

elif page == "Download Reports":

    st.title("Download Reports")

    st.markdown(
        '<p class="subtitle">Download your cleaned datasets and automated reports</p>',
        unsafe_allow_html=True
    )

    if CLEANED_FILE.exists():

        with open(CLEANED_FILE, "rb") as file:

            st.download_button(
                label="Download Cleaned Dataset (CSV)",
                data=file,
                file_name="cleaned_sales_data.csv",
                mime="text/csv"
            )

    if EXCEL_FILE.exists():

        with open(EXCEL_FILE, "rb") as file:

            st.download_button(
                label="Download Data Cleaning Report (Excel)",
                data=file,
                file_name="data_cleaning_report.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

    summary_file = OUTPUT_DIR / "cleaning_summary.csv"

    if summary_file.exists():

        with open(summary_file, "rb") as file:

            st.download_button(
                label="Download Cleaning Summary (CSV)",
                data=file,
                file_name="cleaning_summary.csv",
                mime="text/csv"
            )

    st.success("Your reports are ready for download.")