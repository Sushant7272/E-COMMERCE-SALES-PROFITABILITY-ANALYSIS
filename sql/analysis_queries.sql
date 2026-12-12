-- Business analysis queries

-- 1. Overall KPIs
SELECT
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Total_Orders,
    SUM(Quantity) AS Total_Quantity
FROM sales;

-- 2. Category performance
SELECT
    Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales
GROUP BY Category
ORDER BY Total_Sales DESC;

-- 3. Top 5 products
SELECT
    Product,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales
GROUP BY Product
ORDER BY Total_Sales DESC
LIMIT 5;

-- 4. Region performance
SELECT
    Region,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT Order_ID) AS Total_Orders
FROM sales
GROUP BY Region
ORDER BY Total_Sales DESC;

-- 5. Top 3 products within each category
WITH product_sales AS (
    SELECT
        Product,
        Category,
        SUM(Sales) AS Total_Sales
    FROM sales
    GROUP BY Product, Category
),
ranked_products AS (
    SELECT
        Product,
        Category,
        Total_Sales,
        RANK() OVER (
            PARTITION BY Category
            ORDER BY Total_Sales DESC
        ) AS Product_Rank
    FROM product_sales
)
SELECT *
FROM ranked_products
WHERE Product_Rank <= 3
ORDER BY Category, Product_Rank;

-- 6. Monthly sales and MoM growth
WITH monthly_sales AS (
    SELECT
        strftime('%Y-%m', Order_Date) AS Year_Month,
        SUM(Sales) AS Total_Sales
    FROM sales
    GROUP BY strftime('%Y-%m', Order_Date)
),
sales_with_previous AS (
    SELECT
        Year_Month,
        Total_Sales,
        LAG(Total_Sales) OVER (
            ORDER BY Year_Month
        ) AS Previous_Month_Sales
    FROM monthly_sales
)
SELECT
    Year_Month,
    Total_Sales,
    Previous_Month_Sales,
    ROUND(
        (Total_Sales - Previous_Month_Sales) * 100.0
        / NULLIF(Previous_Month_Sales, 0),
        2
    ) AS MoM_Growth_Percent
FROM sales_with_previous
ORDER BY Year_Month;

-- 7. Region x product ranking
WITH region_product AS (
    SELECT
        Region,
        Product,
        SUM(Sales) AS Total_Sales
    FROM sales
    GROUP BY Region, Product
),
ranked AS (
    SELECT
        Region,
        Product,
        Total_Sales,
        RANK() OVER (
            PARTITION BY Region
            ORDER BY Total_Sales DESC
        ) AS Product_Rank
    FROM region_product
)
SELECT *
FROM ranked
WHERE Product_Rank <= 2
ORDER BY Region, Product_Rank;
