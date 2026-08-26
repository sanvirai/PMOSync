import pandas as pd

# ============================================================
# PMOSync - Dataset Inspection
# ============================================================

# Path to the dataset
file_path = r"D:\PMOSync\Research\dataset\PCOS_data_without_infertility.xlsx"

# ------------------------------------------------------------
# 1. Check all sheets in the Excel file
# ------------------------------------------------------------
excel_file = pd.ExcelFile(file_path)

print("=" * 60)
print("EXCEL SHEETS")
print("=" * 60)

print(excel_file.sheet_names)

# ------------------------------------------------------------
# 2. Read the actual patient-data sheet
# ------------------------------------------------------------
df = pd.read_excel(file_path, sheet_name="Full_new")

# ------------------------------------------------------------
# 3. Dataset size
# ------------------------------------------------------------
print("\n" + "=" * 60)
print("DATASET SIZE")
print("=" * 60)

print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# ------------------------------------------------------------
# 4. Column names
# ------------------------------------------------------------
print("\n" + "=" * 60)
print("ALL COLUMNS")
print("=" * 60)

for i, column in enumerate(df.columns):
    print(f"{i}: {repr(column)}")

# ------------------------------------------------------------
# 5. First 5 rows
# ------------------------------------------------------------
print("\n" + "=" * 60)
print("FIRST 5 ROWS")
print("=" * 60)

print(df.head())

# ------------------------------------------------------------
# 6. Missing values
# ------------------------------------------------------------
print("\n" + "=" * 60)
print("MISSING VALUES")
print("=" * 60)

missing_values = df.isnull().sum()

for column, count in missing_values.items():
    if count > 0:
        print(f"{repr(column)}: {count}")

# ------------------------------------------------------------
# 7. Duplicate rows
# ------------------------------------------------------------
print("\n" + "=" * 60)
print("DUPLICATE ROWS")
print("=" * 60)

print("Number of duplicate rows:", df.duplicated().sum())

# ------------------------------------------------------------
# 8. Data types
# ------------------------------------------------------------
print("\n" + "=" * 60)
print("DATA TYPES")
print("=" * 60)

print(df.dtypes)

print("\n" + "=" * 60)
print("INSPECTION COMPLETE")
print("=" * 60)