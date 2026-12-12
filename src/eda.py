"""
Exploratory Data Analysis for E-commerce Sales
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "ecommerce_sales_cleaned.csv"
OUTPUT_DIR = ROOT / "outputs"
OUTPUT_DIR.mkdir(exist_ok=True)

df = pd.read_csv(DATA_PATH, parse_dates=["Order_Date"])

# KPI calculations
total_sales = df["Sales"].sum()
total_profit = df["Profit"].sum()
total_orders = df["Order_ID"].nunique()
total_quantity = df["Quantity"].sum()
aov = total_sales / total_orders
profit_margin = total_profit / total_sales * 100

kpis = pd.DataFrame({
    "KPI": [
        "Total Sales", "Total Profit", "Total Orders",
        "Total Quantity", "Average Order Value", "Profit Margin"
    ],
    "Value": [
        total_sales, total_profit, total_orders,
        total_quantity, aov, profit_margin
    ],
})
kpis.to_csv(OUTPUT_DIR / "kpi_summary.csv", index=False)

# Category analysis
category = (
    df.groupby("Category")
      .agg(
          Total_Sales=("Sales", "sum"),
          Total_Profit=("Profit", "sum"),
          Total_Orders=("Order_ID", "nunique"),
          Total_Quantity=("Quantity", "sum"),
      )
)
category["Profit_Margin"] = category["Total_Profit"] / category["Total_Sales"] * 100
category["Sales_Contribution_%"] = (
    category["Total_Sales"] / category["Total_Sales"].sum() * 100
)
category.sort_values("Total_Sales", ascending=False).to_csv(
    OUTPUT_DIR / "category_analysis.csv"
)

# Product analysis
product = (
    df.groupby("Product")
      .agg(
          Total_Sales=("Sales", "sum"),
          Total_Profit=("Profit", "sum"),
          Total_Orders=("Order_ID", "nunique"),
          Total_Quantity=("Quantity", "sum"),
      )
)
product["Profit_Margin"] = product["Total_Profit"] / product["Total_Sales"] * 100
product.sort_values("Total_Sales", ascending=False).to_csv(
    OUTPUT_DIR / "product_analysis.csv"
)

# Region analysis
region = (
    df.groupby("Region")
      .agg(
          Total_Sales=("Sales", "sum"),
          Total_Profit=("Profit", "sum"),
          Total_Orders=("Order_ID", "nunique"),
          Total_Quantity=("Quantity", "sum"),
      )
)
region["Profit_Margin"] = region["Total_Profit"] / region["Total_Sales"] * 100
region["Sales_Contribution_%"] = region["Total_Sales"] / region["Total_Sales"].sum() * 100
region.sort_values("Total_Sales", ascending=False).to_csv(
    OUTPUT_DIR / "region_analysis.csv"
)

# Monthly analysis
monthly = (
    df.assign(Year_Month=df["Order_Date"].dt.to_period("M").astype(str))
      .groupby("Year_Month")
      .agg(
          Total_Sales=("Sales", "sum"),
          Total_Profit=("Profit", "sum"),
          Total_Orders=("Order_ID", "nunique"),
          Total_Quantity=("Quantity", "sum"),
      )
      .sort_index()
)
monthly["Profit_Margin"] = monthly["Total_Profit"] / monthly["Total_Sales"] * 100
monthly["Sales_MoM_Growth_%"] = monthly["Total_Sales"].pct_change() * 100
monthly["Profit_MoM_Growth_%"] = monthly["Total_Profit"].pct_change() * 100
monthly.to_csv(OUTPUT_DIR / "monthly_analysis.csv")

# Discount analysis
discount = (
    df.groupby("Discount_Band")
      .agg(
          Total_Sales=("Sales", "sum"),
          Total_Profit=("Profit", "sum"),
          Total_Orders=("Order_ID", "nunique"),
          Avg_Order_Value=("Sales", "mean"),
          Avg_Profit_Margin=("Order_Profit_Margin", "mean"),
      )
)
discount["Sales_Per_Order"] = discount["Total_Sales"] / discount["Total_Orders"]
discount["Profit_Per_Order"] = discount["Total_Profit"] / discount["Total_Orders"]
discount.sort_values("Total_Sales", ascending=False).to_csv(
    OUTPUT_DIR / "discount_analysis.csv"
)

# Correlation
corr = df[["Quantity", "Unit_Price", "Discount", "Sales", "Profit"]].corr()
corr.to_csv(OUTPUT_DIR / "correlation_matrix.csv")

# Chart
top10 = product.sort_values("Total_Sales", ascending=False).head(10)
plt.figure(figsize=(12, 6))
plt.bar(top10.index, top10["Total_Sales"])
plt.title("Top 10 Products by Sales")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(OUTPUT_DIR / "top_10_products_by_sales.png", dpi=180)
plt.close()

print(kpis.to_string(index=False))
