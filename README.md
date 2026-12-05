
# Data Cleaning & Reporting Automation

## Project Overview
This project automates the process of cleaning sales data and generating reports using Python. It identifies and handles missing values, removes duplicate records, standardizes inconsistent data, and creates visual summaries to compare the dataset before and after cleaning.

An interactive Streamlit dashboard allows users to view cleaning results, explore visualizations, and download generated reports.

## Objectives
- Understand data preprocessing and cleaning.
- Handle missing values and duplicate records.
- Standardize inconsistent data.
- Automate report generation.
- Present results through visualizations and an interactive dashboard.

## Key Features
- Missing value detection and handling.
- Duplicate record identification and removal.
- Text standardization and data consistency.
- Automated Excel and CSV report generation.
- Before-and-after data comparison charts.
- Interactive Streamlit dashboard.
- Downloadable cleaned datasets and reports.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- OpenPyXL
- Streamlit

## Project Structure
```text
Data_Cleaning_Reporting_Automation/
│
├── data/
│   ├── sales_data.csv
│   └── unclean_sales_data.csv
│
├── outputs/
│   ├── cleaned_sales_data.csv
│   ├── cleaning_summary.csv
│   ├── data_cleaning_report.xlsx
│   ├── missing_values_comparison.png
│   ├── duplicate_records_comparison.png
│   └── dataset_size_comparison.png
│
├── create_sample_data.py
├── data_cleaning.py
├── report_generator.py
├── visualizations.py
├── app.py
├── requirements.txt
├── .gitignore
└── README.md

```

## How It Works
1. Load the original sales dataset.
2. Create a separate test dataset with sample data-quality issues.
3. Identify and handle missing values.
4. Remove duplicate records.
5. Standardize inconsistent text values.
6. Save the cleaned dataset.
7. Generate an Excel report and CSV summaries.
8. Create visual comparisons.
9. Display results through the Streamlit dashboard.

## How to Run the Project

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Create the sample dataset
```bash
python create_sample_data.py
```

### 3. Clean the dataset
```bash
python data_cleaning.py
```

### 4. Generate the Excel report
```bash
python report_generator.py
```

### 5. Generate visualizations
```bash
python visualizations.py
```

### 6. Launch the dashboard
```bash
python -m streamlit run app.py
```

## Dashboard Pages
- **Overview:** Displays project metrics and cleaned data preview.
- **Data Cleaning:** Shows missing values and cleaning results.
- **Reports & Visualizations:** Displays comparison charts.
- **Download Reports:** Provides downloadable CSV and Excel reports.

## Expected Outputs
- Cleaned sales dataset (CSV)
- Cleaning summary (CSV)
- Automated Excel report
- Missing values comparison chart
- Duplicate records comparison chart
- Dataset size comparison chart

## Dataset Information
The project uses a sales dataset containing 500 original records and 10 columns. A separate test copy is created with deliberately introduced missing values, duplicate records, and inconsistent text values to demonstrate data-cleaning techniques. The original dataset is preserved.

## Conclusion
This project demonstrates how Python can simplify data preprocessing, improve data quality, automate reporting, and present useful insights through visual summaries and an interactive dashboard.