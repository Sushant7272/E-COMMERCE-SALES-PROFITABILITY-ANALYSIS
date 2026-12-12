"""
E-commerce Sales Analytics - ETL Pipeline
Extract -> Transform -> Validate -> Export

Usage:
    python src/etl_pipeline.py

The script expects data/ecommerce_sales_raw.csv and creates
data/ecommerce_sales_cleaned.csv.
"""

from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
RAW_PATH = ROOT / "data" / "ecommerce_sales_raw.csv"
OUTPUT_PATH = ROOT / "data" / "ecommerce_sales_cleaned.csv"


def discount_band(discount: float) -> str:
    if discount == 0:
        return "No Discount"
    if discount <= 0.05:
        return "Low Discount"
    if discount <= 0.10:
        return "Medium Discount"
    return "High Discount"


def transform_data(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()

    # Remove exact duplicate transactions
    df = df.drop_duplicates()

    # Standardize date
    df["Order_Date"] = pd.to_datetime(df["Order_Date"], errors="coerce")

    # Handle missing categorical values
    df["Product"] = df["Product"].fillna("Unknown")
    df["Payment_Mode"] = df["Payment_Mode"].fillna("Unknown")

    # Business assumption used for this practice project:
    # missing discount means no recorded discount.
    df["Discount"] = df["Discount"].fillna(0)

    # Business-rule validation:
    # six records with Quantity > 20 were found to be inconsistent
    # with their recorded sales values during manual validation.
    df = df[df["Quantity"] <= 20].copy()

    # Feature engineering
    df["Order_Value"] = (
        df["Quantity"] * df["Unit_Price"] * (1 - df["Discount"])
    )
    df["Order_Profit_Margin"] = np.where(
        df["Sales"] != 0,
        df["Profit"] / df["Sales"] * 100,
        np.nan,
    )
    df["Year"] = df["Order_Date"].dt.year
    df["Month"] = df["Order_Date"].dt.month
    df["Quarter"] = df["Order_Date"].dt.quarter
    df["Year_Month"] = df["Order_Date"].dt.to_period("M").astype(str)
    df["Discount_Band"] = df["Discount"].apply(discount_band)

    return df


def validate_data(df: pd.DataFrame) -> None:
    assert df["Order_ID"].notna().all(), "Order_ID contains nulls"
    assert df["Order_Date"].notna().all(), "Order_Date contains invalid dates"
    assert df["Sales"].notna().all(), "Sales contains nulls"
    assert df["Profit"].notna().all(), "Profit contains nulls"
    assert df.duplicated().sum() == 0, "Duplicate rows remain"
    assert (df["Quantity"] > 0).all(), "Non-positive quantities found"
    assert (df["Discount"] >= 0).all() and (df["Discount"] <= 1).all(), \
        "Discount must be between 0 and 1"


def main() -> None:
    raw_df = pd.read_csv(RAW_PATH)
    clean_df = transform_data(raw_df)
    validate_data(clean_df)
    clean_df.to_csv(OUTPUT_PATH, index=False)

    print(f"Raw rows: {len(raw_df):,}")
    print(f"Clean rows: {len(clean_df):,}")
    print(f"Removed rows: {len(raw_df) - len(clean_df):,}")
    print(f"Output: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
