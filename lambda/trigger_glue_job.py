import boto3
import os

glue = boto3.client('glue')

def lambda_handler(event, context):
    job_name = os.environ['GLUE_JOB_NAME']
    arguments = {
        '--JOB_NAME': job_name,
        '--RAW_BUCKET': os.environ['RAW_BUCKET'],
        '--PROCESSED_BUCKET': os.environ['PROCESSED_BUCKET'],
        '--TABLE_NAME': event.get('table', 'orders'),
        '--REDSHIFT_JDBC_URL': os.environ['REDSHIFT_JDBC_URL'],
        '--REDSHIFT_USER': os.environ['REDSHIFT_USER'],
        '--REDSHIFT_PASSWORD': os.environ['REDSHIFT_PASSWORD']
    }
    response = glue.start_job_run(
        JobName=job_name,
        Arguments=arguments
    )
    return {
        'statusCode': 200,
        'body': f"Started Glue job {job_name} for table {arguments['--TABLE_NAME']} (RunId: {response['JobRunId']})"
    }
