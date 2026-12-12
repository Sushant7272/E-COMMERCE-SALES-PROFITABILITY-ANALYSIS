# E-commerce Sales Analytics — End-to-End Data Analyst Project

![Python](https://img.shields.io/badge/Python-3.x-blue)
![Pandas](https://img.shields.io/badge/Pandas-EDA-orange)
![SQL](https://img.shields.io/badge/SQL-Analytics-lightgrey)
![Power%20BI](https://img.shields.io/badge/Power%20BI-Dashboard-yellow)
![Snowflake](https://img.shields.io/badge/Snowflake-Concepts-29B5E8)

## Overview

An end-to-end e-commerce analytics project demonstrating the workflow expected from a Data Analyst:

**Raw CSV → Data Quality → Python ETL → Feature Engineering → SQL Analytics → Statistical Analysis → Business Insights → Power BI**

The project focuses on sales, profitability, product/category performance, regional performance, time trends and discount strategy.

> **Portfolio note:** This is a self-created practice/portfolio project. It should be presented as a project rather than as work performed for an employer unless you independently performed equivalent work in that employment.

---

## Business Objectives

1. Measure overall sales and profitability.
2. Identify top-performing products and categories.
3. Compare regional performance.
4. Understand monthly sales trends and MoM growth.
5. Investigate discount effectiveness.
6. Identify data-quality issues using business rules.
7. Create reusable ETL transformations.
8. Reproduce key analysis in SQL.
9. Prepare a Power BI dashboard for management reporting.

---

## Dataset

Source file:

`data/ecommerce_sales_raw.csv`

The dataset contains transactional fields such as:

- Order_ID
- Order_Date
- Customer_ID
- Customer_Type
- Product
- Category
- Quantity
- Unit_Price
- Discount
- Sales
- Profit
- Payment_Mode
- City
- Region

The project keeps both raw and analytical-ready versions of the dataset.

---

## Data Quality & Cleaning

The analysis followed a business-rule-driven approach rather than blindly deleting rows.

### Checks performed

- Data types
- Missing values
- Exact duplicates
- Numeric ranges
- Sales consistency
- Quantity anomalies
- Statistical outliers

### Cleaning decisions

- Exact duplicate transactions were removed.
- Missing `Product` values were labeled `Unknown`.
- Missing `Payment_Mode` values were labeled `Unknown`.
- Missing `Discount` values were treated as 0% for this practice dataset, based on an explicit project assumption.
- Six records with `Quantity > 20` were identified as inconsistent with their recorded sales calculation and excluded from the analytical dataset.

**Important:** In a production environment, those six records would normally be sent back to the source/business owner for correction rather than silently deleted.

---

## Feature Engineering

Created analytical features:

- `Order_Value`
- `Order_Profit_Margin`
- `Year`
- `Month`
- `Quarter`
- `Year_Month`
- `Discount_Band`

Discount bands:

| Discount | Band |
|---|---|
| 0% | No Discount |
| 0–5% | Low Discount |
| >5–10% | Medium Discount |
| >10% | High Discount |

---

## Key KPIs

From the cleaned analytical dataset:

- Total Sales: approximately **₹12.22 Cr**
- Total Profit: approximately **₹1.63 Cr**
- Total Orders: **4,994**
- Total Quantity: **12,115**
- Average Order Value: approximately **₹24,453**
- Overall Profit Margin: approximately **13.36%**

---

## Key Findings

### Category
Electronics is the dominant revenue category, contributing approximately 79% of sales. It is also the largest absolute profit contributor.

### Product
Laptop is the leading product by:
- Sales
- Absolute profit
- Quantity

Shampoo has the highest product-level profit margin in the analysis.

### Region
West is the revenue leader, while South has the highest absolute profit and profit margin.

### Time Series
Monthly sales fluctuate rather than following a perfectly consistent upward trend. Significant month-over-month increases and declines were investigated at product, category and regional levels.

### Discount Strategy
Medium Discount produced the highest overall sales and total profit in the analysis. However, profit per order was lower than No Discount and Low Discount. Product-level analysis showed that the best discount level varies by product.

**Recommendation:** Do not apply a blanket discount policy. Use product/category-level analysis and controlled experiments to evaluate incremental sales against profitability.

---

## Statistics

The project demonstrates:

- Mean
- Median
- Standard deviation
- Percentiles
- IQR
- Outlier detection
- Correlation

A Laptop transaction with approximately ₹5.72 lakh sales was identified as a statistical outlier using the IQR method. Business-rule validation showed that it was a legitimate transaction, not bad data.

**Lesson:** A statistical outlier is not automatically a data-quality error.

---

## SQL Skills Demonstrated

- SELECT
- WHERE
- GROUP BY
- ORDER BY
- Aggregate functions
- DISTINCT COUNT
- INNER JOIN
- LEFT JOIN
- CASE WHEN
- CTEs
- RANK
- DENSE_RANK / ROW_NUMBER concepts
- PARTITION BY
- LAG
- LEAD
- Running totals
- MoM growth
- Top-N analysis

See:

`sql/analysis_queries.sql`

---

## ETL Architecture

```text
             RAW CSV
                |
                v
            EXTRACT
                |
                v
        Python / Pandas
                |
                v
          TRANSFORM
     +-------------------+
     | Cleaning          |
     | Validation        |
     | Feature Creation  |
     +-------------------+
                |
                v
             LOAD
                |
        +-------+-------+
        |               |
        v               v
   SQL Database     Power BI
        |
        v
   Analytics
```

The reusable ETL implementation is in:

`src/etl_pipeline.py`

---

## Incremental Loading

The project also demonstrates the concept of incremental ETL:

- Identify a reliable business key (`Order_ID`).
- Compare incoming records with existing records.
- Insert only new records.
- Use `MERGE`/upsert logic for changed records in a production warehouse.

Reference Snowflake-style SQL:

`sql/incremental_merge_snowflake.sql`

---

## Snowflake Concepts

The project documents a production-style architecture:

```text
Source Files / APIs
        ↓
Cloud Storage
        ↓
Snowflake Stage
        ↓
Raw Table
        ↓
Transformation
        ↓
Analytics Tables
        ↓
Power BI
```

Concepts covered:

- Database
- Schema
- Warehouse
- Stage
- `COPY INTO`
- `MERGE`
- Incremental loading
- Separation of storage and compute

---

## Power BI Dashboard

The recommended dashboard contains three pages.

### Page 1 — Executive Overview

- Total Sales
- Total Profit
- Total Orders
- Average Order Value
- Profit Margin
- Monthly Sales Trend
- Sales by Category
- Sales by Region
- Top 10 Products

### Page 2 — Product & Discount Analysis

- Product sales
- Product profit
- Product margin
- Discount-band sales
- Discount-band profit
- Profit per order
- Category × Discount analysis

### Page 3 — Business Insights

- Revenue concentration
- Regional performance
- Product performance
- Discount trade-offs
- Management recommendations

Power BI instructions and DAX measures are available in:

`powerbi/README.md`

---

## Project Structure

```text
ecommerce-sales-analytics/
│
├── README.md
├── requirements.txt
├── .gitignore
│
├── data/
│   ├── ecommerce_sales_raw.csv
│   └── ecommerce_sales_cleaned.csv
│
├── src/
│   ├── etl_pipeline.py
│   └── eda.py
│
├── sql/
│   ├── schema.sql
│   ├── analysis_queries.sql
│   └── incremental_merge_snowflake.sql
│
├── powerbi/
│   └── README.md
│
├── docs/
│   └── project_notes.md
│
└── outputs/
    └── generated analysis files
```

---

## How to Run

### 1. Clone

```bash
git clone <your-repository-url>
cd ecommerce-sales-analytics
```

### 2. Create environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

### 3. Install packages

```bash
pip install -r requirements.txt
```

### 4. Run ETL

```bash
python src/etl_pipeline.py
```

### 5. Run EDA

```bash
python src/eda.py
```

---

## Interview Talking Points

A concise project explanation:

> "I built an end-to-end e-commerce sales analytics pipeline using Python, Pandas and SQL. I started with raw transactional data, performed data-quality checks and business-rule validation, handled missing values and duplicates, and created derived features such as order value, profit margin and discount bands. I then loaded the analytical dataset into SQL and used joins, CTEs and window functions for business analysis. I investigated sales trends, product/category performance, regional performance and discount effectiveness, and designed a Power BI dashboard for management reporting."

---

## Skills Demonstrated

**Python**
- Pandas
- NumPy
- Matplotlib
- Seaborn concepts

**Statistics**
- Descriptive statistics
- IQR/outliers
- Correlation
- Distribution interpretation

**SQL**
- Aggregations
- Joins
- CTEs
- Window functions
- Time-series analysis

**ETL**
- Extract
- Transform
- Validate
- Load
- Incremental loading concepts

**Data Warehousing**
- Snowflake architecture
- Staging
- `COPY INTO`
- `MERGE`

**BI**
- Power BI
- KPI design
- Dashboard storytelling
- DAX measures

---

## Future Improvements

For a production-grade extension:

- Add automated data-quality tests with Great Expectations or pytest.
- Add a proper star schema.
- Add a Date dimension.
- Add incremental processing using a watermark.
- Move storage to Snowflake.
- Schedule ETL using Airflow.
- Add CI/CD.
- Add Power BI deployment documentation.
- Add customer segmentation and RFM analysis.
- Build a forecasting model for sales.
