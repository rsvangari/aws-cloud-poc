-- Sample Athena query for processed orders
SELECT id, order_date, customer_id, amount, status
FROM "awsdatacatalog"."your_processed_db"."orders"
WHERE order_date >= DATE '2025-01-01';
