import psycopg2
import sys
import os

# Usage: python load_to_redshift.py <csv_s3_path> <table_name>

REDSHIFT_HOST = os.environ.get('REDSHIFT_HOST', 'your-redshift-endpoint')
REDSHIFT_PORT = os.environ.get('REDSHIFT_PORT', '5439')
REDSHIFT_DB = os.environ.get('REDSHIFT_DB', 'ecommercedb')
REDSHIFT_USER = os.environ.get('REDSHIFT_USER', 'masteruser')
REDSHIFT_PASSWORD = os.environ.get('REDSHIFT_PASSWORD', 'MasterUser123!')
REDSHIFT_IAM_ROLE = os.environ.get('REDSHIFT_IAM_ROLE', 'arn:aws:iam::account-id:role/your-redshift-s3-role')

if len(sys.argv) != 3:
    print("Usage: python load_to_redshift.py <csv_s3_path> <table_name>")
    sys.exit(1)

csv_s3_path = sys.argv[1]
table_name = sys.argv[2]

conn = psycopg2.connect(
    host=REDSHIFT_HOST,
    port=REDSHIFT_PORT,
    dbname=REDSHIFT_DB,
    user=REDSHIFT_USER,
    password=REDSHIFT_PASSWORD
)
cur = conn.cursor()

copy_sql = f"""
COPY {table_name}
FROM '{csv_s3_path}'
IAM_ROLE '{REDSHIFT_IAM_ROLE}'
FORMAT AS CSV
IGNOREHEADER 1
TIMEFORMAT 'auto';
"""

try:
    cur.execute(copy_sql)
    conn.commit()
    print(f"Loaded data from {csv_s3_path} into {table_name}.")
except Exception as e:
    print(f"Error: {e}")
    conn.rollback()
finally:
    cur.close()
    conn.close()
