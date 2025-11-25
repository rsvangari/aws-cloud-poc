import sys
import boto3
import pandas as pd
import os
from io import StringIO

# Parameters (passed as environment variables or sys.argv)
RAW_BUCKET = os.environ.get('RAW_BUCKET')
PROCESSED_BUCKET = os.environ.get('PROCESSED_BUCKET')
TABLE_NAME = os.environ.get('TABLE_NAME')

s3 = boto3.client('s3')

raw_key = f"{TABLE_NAME}/data.csv"
processed_key = f"{TABLE_NAME}/data_cleaned.csv"

# Download CSV from S3 (raw)
raw_obj = s3.get_object(Bucket=RAW_BUCKET, Key=raw_key)
raw_data = raw_obj['Body'].read().decode('utf-8')
df = pd.read_csv(StringIO(raw_data))

# Filter out records with null primary key
if 'id' in df.columns:
    df_clean = df[df['id'].notnull()]
else:
    df_clean = df

# Write cleaned CSV to S3 (processed)
csv_buffer = StringIO()
df_clean.to_csv(csv_buffer, index=False)
s3.put_object(Bucket=PROCESSED_BUCKET, Key=processed_key, Body=csv_buffer.getvalue())

print(f"Processed {len(df_clean)} records for table {TABLE_NAME}.")
