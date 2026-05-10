import sys

# ==================================================
# AWS GLUE IMPORTS
# ==================================================

from awsglue.transforms import *
from awsglue.utils import getResolvedOptions
from pyspark.context import SparkContext
from awsglue.context import GlueContext
from awsglue.job import Job

# ==================================================
# PYSPARK IMPORTS
# ==================================================

from pyspark.sql.functions import col, mean


# ==================================================
# GET JOB PARAMETERS
# ==================================================

args = getResolvedOptions(sys.argv, [
    'JOB_NAME',
    's3_input',
    's3_output'])


# ==================================================
# INITIALIZE SPARK + GLUE
# ==================================================

sc = SparkContext()
glueContext = GlueContext(sc)
spark = glueContext.spark_session
job = Job(glueContext)
job.init(args['JOB_NAME'], args)


# ==================================================
# READ CSV DIRECTLY FROM S3                ← FIXED
# (no more Glue Catalog dependency)


print("📥 Reading CSV directly from S3...")

dynamic_frame = glueContext.create_dynamic_frame.from_options(
    connection_type="s3",
    format="csv",
    format_options={
                "withHeader": True,
                "separator": ","},
    connection_options={
                "paths": [args['s3_input']],
                "recurse": True}
                    )       

df = dynamic_frame.toDF()

print(f"✅ Total Rows Before ETL: {df.count()}")


# ==================================================
# REMOVE DUPLICATE ROWS
# ==================================================

print("🧹 Removing duplicate rows...")
df = df.dropDuplicates()
print(f"✅ Rows After Duplicate Removal: {df.count()}")


# ==================================================
# HANDLE MISSING VALUES
# ==================================================

print("⚙️ Handling missing values...")
total_rows = df.count()
for column_name, dtype in df.dtypes:
    null_count = df.filter(col(column_name).isNull()).count()
    missing_percent = (null_count / total_rows) * 100
    print(f"Column: {column_name} | Missing: {round(missing_percent, 2)}%")

    # ==============================================
    # NUMERIC COLUMNS
    # ==============================================

    if dtype in ['int', 'bigint', 'double', 'float']:
        if missing_percent <= 1:
            avg_value = df.select(mean(col(column_name))).collect()[0][0]

            print(f"➡ Filling nulls in {column_name} using average")
            df = df.fillna({column_name: avg_value})

        else:
            print(f"➡ Dropping rows with nulls in {column_name}")

            df = df.filter(col(column_name).isNotNull())


    # ==============================================
    # STRING / OTHER COLUMNS
    # ==============================================

    else:

        if missing_percent > 0:

            print(f"➡ Dropping rows with nulls in {column_name}")

            df = df.filter(col(column_name).isNotNull())


# ==================================================
# FINAL ROW COUNT
# ==================================================

print(f"✅ Final Rows After ETL: {df.count()}")


# ==================================================
# SAVE CLEAN DATA TO S3 AS CSV
# ==================================================

print("💾 Saving processed data to S3 as CSV...")

df.coalesce(1).write \
    .mode("overwrite") \
    .option("header", "true") \
    .option("sep", ",") \
    .csv(args['s3_output'])

print("✅ Processed CSV Data Saved Successfully")


# ==================================================
# COMPLETE GLUE JOB
# ==================================================

job.commit()

print("🎉 Glue ETL Job Completed Successfully")