import sys
from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job
from pyspark.sql.functions import col

# @params: [JOB_NAME, RAW_BUCKET, PROCESSED_BUCKET, TABLE_NAME, REDSHIFT_JDBC_URL, REDSHIFT_USER, REDSHIFT_PASSWORD]
args = getResolvedOptions(sys.argv, [
    'JOB_NAME',
    'RAW_BUCKET',
    'PROCESSED_BUCKET',
    'TABLE_NAME',
    'REDSHIFT_JDBC_URL',
    'REDSHIFT_USER',
    'REDSHIFT_PASSWORD'
])

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)

# S3 paths
table = args['TABLE_NAME']
raw_path = f"s3://{args['RAW_BUCKET']}/{table}/"
processed_path = f"s3://{args['PROCESSED_BUCKET']}/{table}/"


# Read CSV from S3 (raw) as Glue DynamicFrame
raw_dyf = glueContext.create_dynamic_frame.from_options(
    connection_type="s3",
    connection_options={"paths": [raw_path]},
    format="csv",
    format_options={"withHeader": True}
)

# Convert to DataFrame for transformation
df = raw_dyf.toDF()
df_clean = df.filter(col("id").isNotNull())

# Convert back to DynamicFrame
processed_dyf = DynamicFrame.fromDF(df_clean, glueContext, "processed_dyf")

# Write to S3 (processed) and update Glue Catalog
glueContext.write_dynamic_frame.from_options(
    frame=processed_dyf,
    connection_type="s3",
    connection_options={
        "path": processed_path,
        "partitionKeys": []
    },
    format="csv"
)

# Register processed table in Glue Catalog
glueContext.purge_table("default", f"{table}_processed", options={"retention":0})
glueContext.create_dynamic_frame.from_catalog(
    database="default",
    table_name=f"{table}_processed"
)
glueContext.write_dynamic_frame.from_catalog(
    frame=processed_dyf,
    database="default",
    table_name=f"{table}_processed"
)

# Write to Redshift
df_clean.write \
    .format("jdbc") \
    .option("url", args['REDSHIFT_JDBC_URL']) \
    .option("dbtable", table) \
    .option("user", args['REDSHIFT_USER']) \
    .option("password", args['REDSHIFT_PASSWORD']) \
    .option("driver", "com.amazon.redshift.jdbc.Driver") \
    .mode("overwrite") \
    .save()

job.commit()
