# Project Notes

## Important methodology decisions

This project intentionally demonstrates investigation before cleaning.

1. Exact duplicates were removed after confirmation.
2. Missing categorical values were retained as `Unknown` because the original values could not be inferred safely.
3. Missing discount was treated as 0% only after business-rule investigation for this practice dataset.
4. Six records with unusually high quantities were found to violate the expected sales calculation and were excluded from the analytical dataset.
5. A high-value Laptop transaction was flagged by IQR but retained after business validation because its Sales value matched Quantity × Unit Price × (1 − Discount).

## Reproducibility

The raw CSV is retained in `data/ecommerce_sales_raw.csv`.
The analytical-ready dataset is generated/represented in `data/ecommerce_sales_cleaned.csv`.
The transformation logic is reproducible through `src/etl_pipeline.py`.

## Portfolio honesty

This is a portfolio/practice project built to demonstrate Data Analyst skills. Do not represent it as an HCL client project or as production work unless that is factually true.
