import pandas as pd
import os

# ============================================================
# PMOSync - Dataset Cleaning
# ============================================================

# File locations
input_file = r"D:\PMOSync\Research\dataset\PCOS_data_without_infertility.xlsx"
output_file = r"D:\PMOSync\Research\dataset\PMOSync_cleaned_dataset.csv"

# ------------------------------------------------------------
# 1. Read the actual patient-data sheet
# ------------------------------------------------------------
df = pd.read_excel(input_file, sheet_name="Full_new")

print("=" * 60)
print("ORIGINAL DATASET")
print("=" * 60)
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# ------------------------------------------------------------
# 2. Remove completely unnecessary columns
# ------------------------------------------------------------

# Remove the empty unnamed column
df = df.drop(columns=["Unnamed: 44"], errors="ignore")

# ------------------------------------------------------------
# 3. Clean column names
# ------------------------------------------------------------

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# ------------------------------------------------------------
# 4. Convert columns containing numeric values
# ------------------------------------------------------------

numeric_columns = [
    "II    beta-HCG(mIU/mL)",
    "AMH(ng/mL)",
    "Marraige Status (Yrs)",
    "Fast food (Y/N)"
]

for column in numeric_columns:
    if column in df.columns:
        df[column] = pd.to_numeric(df[column], errors="coerce")

# ------------------------------------------------------------
# 5. Handle missing values
# ------------------------------------------------------------

# Marriage status:
# Replace the one missing value with the median
if "Marraige Status (Yrs)" in df.columns:
    median_value = df["Marraige Status (Yrs)"].median()
    df["Marraige Status (Yrs)"] = (
        df["Marraige Status (Yrs)"].fillna(median_value)
    )

# Fast food:
# Replace the one missing value with the most common value
if "Fast food (Y/N)" in df.columns:
    mode_value = df["Fast food (Y/N)"].mode()[0]
    df["Fast food (Y/N)"] = (
        df["Fast food (Y/N)"].fillna(mode_value)
    )

# For laboratory values that may contain missing/non-numeric entries,
# use the median of the available values.
for column in ["II    beta-HCG(mIU/mL)", "AMH(ng/mL)"]:
    if column in df.columns:
        df[column] = df[column].fillna(df[column].median())

# ------------------------------------------------------------
# 6. Check duplicate rows
# ------------------------------------------------------------

duplicates = df.duplicated().sum()

print("\n" + "=" * 60)
print("DUPLICATE CHECK")
print("=" * 60)
print("Duplicate rows:", duplicates)

# ------------------------------------------------------------
# 7. Check remaining missing values
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("REMAINING MISSING VALUES")
print("=" * 60)

missing_values = df.isnull().sum()

remaining_missing = missing_values[missing_values > 0]

if len(remaining_missing) == 0:
    print("No missing values remain.")
else:
    print(remaining_missing)

# ------------------------------------------------------------
# 8. Save cleaned dataset
# ------------------------------------------------------------

df.to_csv(output_file, index=False)

print("\n" + "=" * 60)
print("CLEANED DATASET SAVED")
print("=" * 60)
print(output_file)

print("\nFinal dataset shape:")
print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

print("\nCleaning completed successfully.")