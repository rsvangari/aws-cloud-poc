from pyspark.sql import SparkSession
from pyspark.sql.functions import col

spark = SparkSession.builder.appName('EcommerceEMRJob').getOrCreate()

# Example: Read from S3 raw bucket
df = spark.read.option('header', 'true').csv('s3://your-raw-bucket/orders/')

# Example transformation: filter out records with null id
df_clean = df.filter(col('id').isNotNull())

# Write to S3 processed bucket
df_clean.write.mode('overwrite').csv('s3://your-processed-bucket/orders/')

# Optionally, write to Redshift using JDBC (requires driver)
# df_clean.write.format('jdbc')... (see Glue job for details)

spark.stop()
