-- Snowflake-style incremental load pattern (reference)
-- This is documentation/example SQL, not executed by the SQLite demo.

MERGE INTO sales_target AS t
USING sales_staging AS s
ON t.Order_ID = s.Order_ID

WHEN MATCHED THEN
    UPDATE SET
        t.Sales = s.Sales,
        t.Profit = s.Profit,
        t.Discount = s.Discount,
        t.Updated_At = CURRENT_TIMESTAMP()

WHEN NOT MATCHED THEN
    INSERT (
        Order_ID,
        Customer_ID,
        Product,
        Sales,
        Profit,
        Discount,
        Updated_At
    )
    VALUES (
        s.Order_ID,
        s.Customer_ID,
        s.Product,
        s.Sales,
        s.Profit,
        s.Discount,
        CURRENT_TIMESTAMP()
    );
