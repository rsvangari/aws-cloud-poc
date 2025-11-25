import json
import boto3
import os

def lambda_handler(event, context):
    table = event.get('table', 'orders')
    # Example: send notification (CloudWatch, SNS, etc.)
    print(f"ETL job for table {table} completed successfully.")
    return {
        'statusCode': 200,
        'body': json.dumps({'message': f'ETL job for {table} completed.'})
    }
