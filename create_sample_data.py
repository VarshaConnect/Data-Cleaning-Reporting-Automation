
import pandas as pd
from pathlib import Path

# Project folder
BASE_DIR = Path(__file__).resolve().parent

# Original dataset from Task 3
input_file = BASE_DIR / "data" / "sales_data.csv"

# New test dataset for Task 4
output_file = BASE_DIR / "data" / "unclean_sales_data.csv"

# Load original dataset
df = pd.read_csv(input_file)

# Create a separate copy
unclean_df = df.copy()

# Add missing values
unclean_df.loc[5, "Product"] = None
unclean_df.loc[12, "Region"] = None
unclean_df.loc[20, "Quantity"] = None
unclean_df.loc[30, "Unit Price"] = None

# Add duplicate rows
duplicates = unclean_df.iloc[[0, 1, 2]].copy()
unclean_df = pd.concat(
    [unclean_df, duplicates],
    ignore_index=True
)

# Add inconsistent text entries
unclean_df.loc[40, "Region"] = " north "
unclean_df.loc[41, "Region"] = "SOUTH"
unclean_df.loc[42, "Category"] = " electronics "
unclean_df.loc[43, "Product"] = " laptop "

# Save the test dataset
unclean_df.to_csv(output_file, index=False)

print("Sample dataset created successfully!")
print(f"Original records: {len(df)}")
print(f"Test dataset records: {len(unclean_df)}")
print(f"Saved at: {output_file}")
