
import pandas as pd
from pathlib import Path
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

# Load datasets
original_df = pd.read_csv(DATA_DIR / "unclean_sales_data.csv")
cleaned_df = pd.read_csv(OUTPUT_DIR / "cleaned_sales_data.csv")

# Create Excel report
report_file = OUTPUT_DIR / "data_cleaning_report.xlsx"

with pd.ExcelWriter(report_file, engine="openpyxl") as writer:

    # Sheet 1: Cleaning Summary
    summary = pd.DataFrame({
        "Metric": [
            "Original Records",
            "Cleaned Records",
            "Records Removed",
            "Missing Values Before",
            "Missing Values After",
            "Duplicate Rows Before",
            "Duplicate Rows After"
        ],
        "Value": [
            len(original_df),
            len(cleaned_df),
            len(original_df) - len(cleaned_df),
            int(original_df.isnull().sum().sum()),
            int(cleaned_df.isnull().sum().sum()),
            int(original_df.duplicated().sum()),
            int(cleaned_df.duplicated().sum())
        ]
    })

    summary.to_excel(writer, sheet_name="Cleaning Summary", index=False)

    # Sheet 2: Missing Values
    missing_report = pd.DataFrame({
        "Column": original_df.columns,
        "Missing Before": original_df.isnull().sum().values,
        "Missing After": cleaned_df.isnull().sum().values
    })

    missing_report.to_excel(writer, sheet_name="Missing Values", index=False)

    # Sheet 3: Dataset Overview
    overview = pd.DataFrame({
        "Column": cleaned_df.columns,
        "Data Type": cleaned_df.dtypes.astype(str).values,
        "Non-Empty Values": cleaned_df.notnull().sum().values
    })

    overview.to_excel(writer, sheet_name="Dataset Overview", index=False)

    # Sheet 4: Cleaned Data
    cleaned_df.to_excel(writer, sheet_name="Cleaned Data", index=False)

# Format Excel workbook
workbook = load_workbook(report_file)

header_fill = PatternFill(
    start_color="17365D",
    end_color="17365D",
    fill_type="solid"
)

for worksheet in workbook.worksheets:

    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions

    for cell in worksheet[1]:
        cell.font = Font(
            bold=True,
            color="FFFFFF"
        )
        cell.fill = header_fill
        cell.alignment = Alignment(horizontal="center")

    for column_cells in worksheet.columns:
        max_length = 0
        column_letter = get_column_letter(column_cells[0].column)

        for cell in column_cells:
            if cell.value is not None:
                max_length = max(max_length, len(str(cell.value)))

        worksheet.column_dimensions[column_letter].width = min(
            max_length + 4, 35
        )

workbook.save(report_file)

print("\n========== EXCEL REPORT GENERATED ==========")
print(f"Excel report saved successfully at:\n{report_file}")
print("\nSheets included:")
print("1. Cleaning Summary")
print("2. Missing Values")
print("3. Dataset Overview")
print("4. Cleaned Data")