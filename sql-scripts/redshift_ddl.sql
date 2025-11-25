-- Sample Redshift DDL for e-commerce orders table
CREATE TABLE IF NOT EXISTS orders (
    id BIGINT PRIMARY KEY,
    order_date TIMESTAMP,
    customer_id BIGINT,
    amount DECIMAL(10,2),
    status VARCHAR(32)
);
