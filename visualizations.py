
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# Load datasets
unclean_df = pd.read_csv(DATA_DIR / "unclean_sales_data.csv")
cleaned_df = pd.read_csv(OUTPUT_DIR / "cleaned_sales_data.csv")

# Calculate data quality metrics
missing_before = int(unclean_df.isnull().sum().sum())
missing_after = int(cleaned_df.isnull().sum().sum())

duplicates_before = int(unclean_df.duplicated().sum())
duplicates_after = int(cleaned_df.duplicated().sum())

records_before = len(unclean_df)
records_after = len(cleaned_df)

# Chart 1: Missing Values Comparison
plt.figure(figsize=(8, 5))

plt.bar(
    ["Before Cleaning", "After Cleaning"],
    [missing_before, missing_after]
)

plt.title("Missing Values Before and After Cleaning")
plt.ylabel("Number of Missing Values")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "missing_values_comparison.png", dpi=300)
plt.close()

# Chart 2: Duplicate Records Comparison
plt.figure(figsize=(8, 5))

plt.bar(
    ["Before Cleaning", "After Cleaning"],
    [duplicates_before, duplicates_after]
)

plt.title("Duplicate Records Before and After Cleaning")
plt.ylabel("Number of Duplicate Rows")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "duplicate_records_comparison.png", dpi=300)
plt.close()

# Chart 3: Dataset Size Comparison
plt.figure(figsize=(8, 5))

plt.bar(
    ["Before Cleaning", "After Cleaning"],
    [records_before, records_after]
)

plt.title("Dataset Size Before and After Cleaning")
plt.ylabel("Number of Records")
plt.tight_layout()

plt.savefig(OUTPUT_DIR / "dataset_size_comparison.png", dpi=300)
plt.close()

print("\n========== VISUALIZATIONS GENERATED ==========")
print("1. missing_values_comparison.png")
print("2. duplicate_records_comparison.png")
print("3. dataset_size_comparison.png")

print(f"\nAll charts saved in: {OUTPUT_DIR}")
