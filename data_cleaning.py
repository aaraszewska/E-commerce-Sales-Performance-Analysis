"""
data_cleaning.py
----------------
Cleans the raw e-commerce sales CSV and writes a production-ready file
to data/ecommerce_sales_clean.csv.

Steps performed
---------------
1. Load raw data
2. Parse and validate order_date; drop rows with unparseable dates
3. Drop duplicate order_ids
4. Impute missing revenue from unit_price, quantity and discount
5. Enforce correct data types
6. Remove records with negative or zero unit_price / quantity
7. Standardise text columns (strip whitespace, title-case categories)
8. Add derived columns: year, month, month_name, quarter
9. Save cleaned dataset

Usage
-----
    python data_cleaning.py
"""

import pandas as pd

RAW_PATH   = "data/ecommerce_sales_raw.csv"
CLEAN_PATH = "data/ecommerce_sales_clean.csv"


def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path, dtype=str)
    print(f"[load]    {len(df):,} rows loaded from {path}")
    return df


def parse_dates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
    df = df.dropna(subset=["order_date"])
    dropped = before - len(df)
    print(f"[dates]   dropped {dropped} row(s) with unparseable dates → {len(df):,} remain")
    return df


def remove_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df = df.drop_duplicates(subset=["order_id"])
    dropped = before - len(df)
    print(f"[dedup]   dropped {dropped} duplicate order_id(s) → {len(df):,} remain")
    return df


def cast_numerics(df: pd.DataFrame) -> pd.DataFrame:
    for col in ["quantity", "unit_price", "discount", "revenue"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    return df


def impute_revenue(df: pd.DataFrame) -> pd.DataFrame:
    mask = df["revenue"].isna()
    df.loc[mask, "revenue"] = (
        df.loc[mask, "unit_price"]
        * df.loc[mask, "quantity"]
        * (1 - df.loc[mask, "discount"].fillna(0))
    ).round(2)
    print(f"[impute]  imputed {mask.sum()} missing revenue value(s)")
    return df


def filter_invalid(df: pd.DataFrame) -> pd.DataFrame:
    before = len(df)
    df = df[(df["unit_price"] > 0) & (df["quantity"] > 0) & (df["revenue"] >= 0)]
    dropped = before - len(df)
    print(f"[filter]  dropped {dropped} row(s) with invalid price/qty/revenue → {len(df):,} remain")
    return df


def standardise_text(df: pd.DataFrame) -> pd.DataFrame:
    for col in ["customer_segment", "category", "region", "payment_method", "order_status"]:
        df[col] = df[col].str.strip().str.title()
    return df


def add_derived_columns(df: pd.DataFrame) -> pd.DataFrame:
    df["year"]       = df["order_date"].dt.year
    df["month"]      = df["order_date"].dt.month
    df["month_name"] = df["order_date"].dt.strftime("%b")
    df["quarter"]    = "Q" + df["order_date"].dt.quarter.astype(str)
    return df


def save(df: pd.DataFrame, path: str) -> None:
    df.to_csv(path, index=False, date_format="%Y-%m-%d")
    print(f"[save]    {len(df):,} clean rows written to {path}")


def main() -> None:
    df = load_data(RAW_PATH)
    df = parse_dates(df)
    df = remove_duplicates(df)
    df = cast_numerics(df)
    df = impute_revenue(df)
    df = filter_invalid(df)
    df = standardise_text(df)
    df = add_derived_columns(df)
    save(df, CLEAN_PATH)
    print("\nData cleaning complete.")


if __name__ == "__main__":
    main()
