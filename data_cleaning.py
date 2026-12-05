
import pandas as pd
import numpy as np
from pathlib import Path

# Project folder paths
BASE_DIR = Path(__file__).resolve().parent
INPUT_FILE = BASE_DIR / "data" / "unclean_sales_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load unclean dataset
df = pd.read_csv(INPUT_FILE)

print("\n========== DATA CLEANING REPORT ==========")

# 1. Initial dataset information
print("\nOriginal dataset shape:", df.shape)

# 2. Check missing values
missing_before = df.isnull().sum()

print("\nMissing Values Before Cleaning:")
print(missing_before[missing_before > 0])

# 3. Check duplicate records
duplicates_before = df.duplicated().sum()
print("\nDuplicate Rows Before Cleaning:", duplicates_before)

# 4. Standardize text columns
text_columns = df.select_dtypes(include=["object"]).columns

for column in text_columns:
    df[column] = df[column].apply(
        lambda value: value.strip() if isinstance(value, str) else value
    )

# Standardize selected text columns
if "Region" in df.columns:
    df["Region"] = df["Region"].str.title()

if "Category" in df.columns:
    df["Category"] = df["Category"].str.title()

if "Product" in df.columns:
    df["Product"] = df["Product"].str.title()

# 5. Convert date column
if "Order Date" in df.columns:
    df["Order Date"] = pd.to_datetime(
        df["Order Date"],
        dayfirst=True,
        errors="coerce"
    )

# 6. Handle missing values
for column in df.columns:

    if df[column].isnull().sum() > 0:

        if pd.api.types.is_numeric_dtype(df[column]):
            df[column] = df[column].fillna(df[column].median())

        else:
            mode_values = df[column].mode()

            if not mode_values.empty:
                df[column] = df[column].fillna(mode_values[0])
            else:
                df[column] = df[column].fillna("Unknown")

# 7. Remove duplicate rows
df = df.drop_duplicates()

# 8. Save cleaned dataset
cleaned_file = OUTPUT_DIR / "cleaned_sales_data.csv"
df.to_csv(cleaned_file, index=False)

# 9. Generate cleaning summary
missing_after = df.isnull().sum()
duplicates_after = df.duplicated().sum()

summary = pd.DataFrame({
    "Metric": [
        "Original Records",
        "Cleaned Records",
        "Missing Values Before",
        "Missing Values After",
        "Duplicate Rows Before",
        "Duplicate Rows After"
    ],
    "Value": [
        503,
        len(df),
        int(missing_before.sum()),
        int(missing_after.sum()),
        int(duplicates_before),
        int(duplicates_after)
    ]
})

summary_file = OUTPUT_DIR / "cleaning_summary.csv"
summary.to_csv(summary_file, index=False)

# 10. Display results
print("\n========== CLEANING COMPLETED ==========")
print("\nCleaned dataset shape:", df.shape)
print("\nMissing Values After Cleaning:", int(missing_after.sum()))
print("Duplicate Rows After Cleaning:", duplicates_after)

print("\nFiles saved successfully:")
print(cleaned_file)
print(summary_file)
