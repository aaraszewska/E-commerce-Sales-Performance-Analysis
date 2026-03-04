"""
data_cleaning.py
----------------
Cleans the raw e-commerce sales dataset:
  - Removes duplicate orders
  - Standardises date formats
  - Handles missing / null values
  - Validates numeric columns (non-negative unit price, quantity)
  - Derives helper columns (Year, Month, Quarter, YearMonth)
  - Saves the cleaned dataset to data/cleaned_sales_data.csv and .xlsx

Run:  python scripts/data_cleaning.py
"""

import os
import sys
import pandas as pd

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
BASE_DIR = os.path.join(os.path.dirname(__file__), "..")
RAW_PATH = os.path.join(BASE_DIR, "data", "ecommerce_sales_data.csv")
CLEAN_CSV = os.path.join(BASE_DIR, "data", "cleaned_sales_data.csv")
CLEAN_XLSX = os.path.join(BASE_DIR, "data", "cleaned_sales_data.xlsx")

# ---------------------------------------------------------------------------
# Load
# ---------------------------------------------------------------------------
if not os.path.exists(RAW_PATH):
    sys.exit(
        f"Raw data file not found: {RAW_PATH}\n"
        "Run  python scripts/generate_data.py  first."
    )

print(f"Loading raw data from: {RAW_PATH}")
df = pd.read_csv(RAW_PATH, parse_dates=["Order Date"])
print(f"  Rows loaded : {len(df):,}")

# ---------------------------------------------------------------------------
# 1. Remove duplicate Order IDs
# ---------------------------------------------------------------------------
before = len(df)
df.drop_duplicates(subset=["Order ID"], keep="first", inplace=True)
removed = before - len(df)
print(f"  Duplicates removed : {removed}")

# ---------------------------------------------------------------------------
# 2. Drop rows with critical missing values
# ---------------------------------------------------------------------------
critical_cols = ["Order ID", "Order Date", "Customer ID", "Revenue", "Status"]
before = len(df)
df.dropna(subset=critical_cols, inplace=True)
print(f"  Rows dropped (missing critical values) : {before - len(df)}")

# ---------------------------------------------------------------------------
# 3. Fill non-critical missing values
# ---------------------------------------------------------------------------
df["Discount"] = df["Discount"].fillna(0.0)
df["Region"] = df["Region"].fillna("Unknown")
df["Customer Segment"] = df["Customer Segment"].fillna("Consumer")

# ---------------------------------------------------------------------------
# 4. Validate numeric ranges
# ---------------------------------------------------------------------------
df = df[df["Unit Price"] > 0]
df = df[df["Quantity"] > 0]
print(f"  Rows after numeric validation : {len(df):,}")

# ---------------------------------------------------------------------------
# 5. Standardise string columns
# ---------------------------------------------------------------------------
for col in ["Category", "Region", "Customer Segment", "Status"]:
    df[col] = df[col].str.strip().str.title()
df["Product Name"] = df["Product Name"].str.strip()

# ---------------------------------------------------------------------------
# 6. Derive date helper columns
# ---------------------------------------------------------------------------
df["Year"]      = df["Order Date"].dt.year
df["Month"]     = df["Order Date"].dt.month
df["Month Name"] = df["Order Date"].dt.strftime("%b")
df["Quarter"]   = df["Order Date"].dt.quarter.map(lambda q: f"Q{q}")
df["YearMonth"] = df["Order Date"].dt.to_period("M").astype(str)

# ---------------------------------------------------------------------------
# 7. Save
# ---------------------------------------------------------------------------
df.to_csv(CLEAN_CSV, index=False)
print(f"\nCleaned CSV  saved → {CLEAN_CSV}  ({len(df):,} rows)")

try:
    df.to_excel(CLEAN_XLSX, index=False, engine="openpyxl", sheet_name="Cleaned Data")
    print(f"Cleaned Excel saved → {CLEAN_XLSX}")
except Exception as exc:
    print(f"Excel export skipped: {exc}")
