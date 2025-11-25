-- Usage: Run this in Athena to create an external table for processed S3 data
CREATE EXTERNAL TABLE IF NOT EXISTS your_processed_db.orders (
  id BIGINT,
  order_date TIMESTAMP,
  customer_id BIGINT,
  amount DECIMAL(10,2),
  status STRING
)
ROW FORMAT SERDE 'org.apache.hadoop.hive.serde2.OpenCSVSerde'
WITH SERDEPROPERTIES (
  'separatorChar' = ',',
  'quoteChar' = '"',
  'escapeChar' = '\\'
)
LOCATION 's3://your-processed-bucket/orders/'
TBLPROPERTIES ('has_encrypted_data'='false');
