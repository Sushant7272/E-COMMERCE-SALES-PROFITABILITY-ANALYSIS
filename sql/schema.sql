-- SQLite analytical schema
-- The Python ETL pipeline loads the final sales table.
-- These lookup tables demonstrate a simple analytical model.

CREATE TABLE IF NOT EXISTS customers AS
SELECT DISTINCT
    Customer_ID,
    Customer_Type,
    City,
    Region
FROM sales;

CREATE TABLE IF NOT EXISTS products AS
SELECT DISTINCT
    Product,
    Category,
    Unit_Price
FROM sales;
