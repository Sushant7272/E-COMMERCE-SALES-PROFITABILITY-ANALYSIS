# Power BI Dashboard Guide

## Data source
Load `data/ecommerce_sales_cleaned.csv` into Power BI.

## Recommended model
For a compact portfolio project, a single analytical fact table is sufficient.
For a production/star-schema version, split the data into:
- FactSales
- DimProduct
- DimCustomer
- DimDate
- DimRegion

## Measures

```DAX
Total Sales = SUM(sales[Sales])

Total Profit = SUM(sales[Profit])

Total Orders = DISTINCTCOUNT(sales[Order_ID])

Total Quantity = SUM(sales[Quantity])

Average Order Value = DIVIDE([Total Sales], [Total Orders])

Profit Margin = DIVIDE([Total Profit], [Total Sales])

Sales Contribution % =
DIVIDE(
    [Total Sales],
    CALCULATE([Total Sales], ALL(sales))
)
```

## Dashboard Page 1 — Executive Overview
Cards:
- Total Sales
- Total Profit
- Total Orders
- Average Order Value
- Profit Margin

Charts:
- Monthly Sales Trend
- Sales by Category
- Sales by Region
- Top 10 Products

Slicers:
- Year
- Region
- Category
- Discount Band

## Dashboard Page 2 — Product & Discount
- Product Sales / Profit table
- Top products bar chart
- Sales by Discount Band
- Profit per Order by Discount Band
- Category x Discount matrix

## Dashboard Page 3 — Business Insights
Focus on:
- Electronics revenue concentration
- Laptop as leading product
- South vs West profitability/revenue
- Medium discount vs no discount trade-off
- Product-level differences in discount performance

## Design guidance
Use a clean corporate layout:
- One consistent font
- Clear KPI cards
- Minimal gridlines
- Currency formatted in ₹ Cr / ₹ L where appropriate
- Slicers grouped in a dedicated area
- Titles written as business questions
- Avoid excessive pie/donut charts
