import pandas as pd

# ============================================================
# PMOSync - Exploratory Data Analysis
# ============================================================

file_path = r"D:\PMOSync\Research\dataset\PMOSync_cleaned_dataset.csv"

# Load cleaned dataset
df = pd.read_csv(file_path)

# ------------------------------------------------------------
# 1. Basic information
# ------------------------------------------------------------

print("=" * 60)
print("DATASET OVERVIEW")
print("=" * 60)

print(f"Rows: {df.shape[0]}")
print(f"Columns: {df.shape[1]}")

# ------------------------------------------------------------
# 2. Target variable distribution
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("PMOS DISTRIBUTION")
print("=" * 60)

print(df["PCOS (Y/N)"].value_counts())

print("\nPercentage:")
print(df["PCOS (Y/N)"].value_counts(normalize=True) * 100)

# ------------------------------------------------------------
# 3. Numerical statistics
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("NUMERICAL STATISTICS")
print("=" * 60)

print(df.describe().T)

# ------------------------------------------------------------
# 4. Core PMOSync variables
# ------------------------------------------------------------

core_columns = [
    " Age (yrs)",
    "Weight (Kg)",
    "Height(Cm)",
    "BMI",
    "Cycle(R/I)",
    "Cycle length(days)",
    "Weight gain(Y/N)",
    "hair growth(Y/N)",
    "Skin darkening (Y/N)",
    "Hair loss(Y/N)",
    "Pimples(Y/N)",
    "Fast food (Y/N)",
    "Reg.Exercise(Y/N)"
]

print("\n" + "=" * 60)
print("CORE PMOSYNC VARIABLES")
print("=" * 60)

for column in core_columns:
    if column in df.columns:
        print(f"\n--- {column} ---")
        print(df[column].describe())

# ------------------------------------------------------------
# 5. Correlation with PMOS target
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("CORRELATION WITH PMOS TARGET")
print("=" * 60)

correlations = df.corr(numeric_only=True)["PCOS (Y/N)"].sort_values(
    ascending=False
)

print(correlations)

# ------------------------------------------------------------
# 6. Analysis complete
# ------------------------------------------------------------

print("\n" + "=" * 60)
print("EXPLORATORY ANALYSIS COMPLETE")
print("=" * 60)