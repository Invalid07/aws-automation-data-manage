# # step3_etl.py

# import io
# import boto3
# import json
# import time
# import pandas as pd
# from config import *


# # =========================================
# # AWS CLIENTS
# # =========================================

# s3 = boto3.client(
#     "s3",
#     region_name=AWS_REGION
# )

# glue = boto3.client(
#     "glue",
#     region_name=AWS_REGION
# )

# lambda_client = boto3.client(
#     "lambda",
#     region_name=AWS_REGION
# )


# # =========================================
# # MAIN ETL ROUTER
# # =========================================

# def run_etl(file_name):

#     print("\n📏 Checking file size...")

#     response = s3.head_object(
#         Bucket=RAW_BUCKET,
#         Key=f"uploads/{file_name}"
#     )

#     size_mb = response["ContentLength"] / (1024 * 1024)

#     print(f"📦 File Size: {round(size_mb, 2)} MB")


#     # =====================================
#     # SMALL FILE → AWS LAMBDA ETL
#     # =====================================

#     if size_mb < GLUE_THRESHOLD:

#         print("\n⚡ SMALL FILE DETECTED")
#         print("🚀 Triggering AWS Lambda ETL...")

#         trigger_lambda(file_name)

#         # SAVE AS PARQUET AFTER LAMBDA
#         save_as_parquet(file_name)


#     # =====================================
#     # LARGE FILE → GLUE ETL
#     # =====================================

#     else:

#         print("\n🔄 LARGE FILE DETECTED")

#         # STEP 1 → START GLUE CRAWLER
#         start_glue_crawler()

#         # STEP 2 → WAIT FOR CRAWLER
#         wait_for_crawler()

#         # STEP 3 → START GLUE JOB
#         start_glue_job(file_name)

#         # SAVE AS PARQUET AFTER GLUE
#         save_as_parquet(file_name)


# # =========================================
# # TRIGGER AWS LAMBDA
# # =========================================

# def trigger_lambda(file_name):

#     try:
#         response = lambda_client.invoke(
#             FunctionName="small-file-etl",
#             InvocationType="Event",
#             Payload=json.dumps({
#                 "file_name": file_name,
#                 "raw_bucket": RAW_BUCKET,
#                 "processed_bucket": PROCESSED_BUCKET})
#         )
#         print("✅ Lambda Function Triggered")

#     except Exception as e:
#         print(f"❌ Lambda Trigger Failed: {e}")


# # =========================================
# # START GLUE CRAWLER
# # =========================================

# def start_glue_crawler():

#     print("\n🕷️ Starting Glue Crawler...")

#     try:
#         glue.start_crawler(Name=GLUE_CRAWLER_NAME)

#         print("✅ Glue Crawler Started")

#     except glue.exceptions.CrawlerRunningException:
#         print("⚠️ Crawler Already Running")

#     except Exception as e:
#         print(f"❌ Crawler Error: {e}")


# # =========================================
# # WAIT FOR CRAWLER TO COMPLETE
# # =========================================

# def wait_for_crawler():
#     print("\n⏳ Waiting For Glue Crawler Completion...")
#     while True:
#         response = glue.get_crawler( Name=GLUE_CRAWLER_NAME)
#         crawler_state = response["Crawler"]["State"]

#         print(f"Crawler State: {crawler_state}")

#         if crawler_state == "READY":
#             break

#         time.sleep(10)

#     print("✅ Glue Data Catalog Updated")


# # =========================================
# # START GLUE JOB
# # =========================================

# def start_glue_job(file_name):

#     print("\n🚀 Starting Glue ETL Job...")

#     try:
#         response = glue.start_job_run(
#             JobName=GLUE_JOB_NAME,Arguments={
#                             # "--database": GLUE_DATABASE,
#                             # "--table_name": GLUE_TABLE,
#                             "--s3_input":
#                                 f"s3://{RAW_BUCKET}/uploads/{file_name}",
#                             "--s3_output":
#                                 f"s3://{PROCESSED_BUCKET}/processed/"})

#         job_run_id = response["JobRunId"]

#         print("✅ Glue Job Started")
#         print(f"🆔 Job Run ID: {job_run_id}")

#     except Exception as e:

#         print(f"❌ Glue Job Failed: {e}")


# # =========================================
# # SAVE FILE AS PARQUET TO PROCESSED BUCKET
# # =========================================

# def save_as_parquet(file_name):

#     print("\n💾 Converting & Saving as Parquet...")

#     try:

#         # READ CSV FROM RAW BUCKET
#         response = s3.get_object(Bucket=RAW_BUCKET,Key=f"uploads/{file_name}")
#         df = pd.read_csv(io.BytesIO(response["Body"].read()))

#         # CONVERT TO PARQUET IN MEMORY
#         parquet_buffer = io.BytesIO()
#         df.to_parquet(parquet_buffer, index=False, engine="pyarrow")
#         parquet_buffer.seek(0)

#         # UPLOAD PARQUET TO PROCESSED BUCKET
#         parquet_key = f"processed/{file_name.replace('.csv', '.parquet')}"

#         s3.put_object(
#             Bucket=PROCESSED_BUCKET,
#             Key=parquet_key,
#             Body=parquet_buffer.getvalue()
#         )

#         print(f"✅ Parquet Saved: s3://{PROCESSED_BUCKET}/{parquet_key}")
#         print(f"📊 Rows: {len(df)} | Columns: {len(df.columns)}")

#     except Exception as e:

#         print(f"❌ Parquet Save Failed: {e}")



# --------------------------------------------try to run etl--------------------------------------------

# step3_etl.py

# import io
# import boto3
# import json
# import time
# import pandas as pd
# from config import *


# # =========================================
# # AWS CLIENTS
# # =========================================

# s3 = boto3.client(
#     "s3",
#     region_name=AWS_REGION
# )

# glue = boto3.client(
#     "glue",
#     region_name=AWS_REGION
# )

# lambda_client = boto3.client(
#     "lambda",
#     region_name=AWS_REGION
# )


# # =========================================
# # MAIN ETL ROUTER
# # =========================================

# def run_etl(file_name):

#     print("\n📏 Checking file size...")

#     response = s3.head_object(
#         Bucket=RAW_BUCKET,
#         Key=f"uploads/{file_name}"
#     )

#     size_mb = response["ContentLength"] / (1024 * 1024)

#     print(f"📦 File Size: {round(size_mb, 2)} MB")


#     # =====================================
#     # SMALL FILE → AWS LAMBDA ETL
#     # =====================================

#     if size_mb < GLUE_THRESHOLD:

#         print("\n⚡ SMALL FILE DETECTED")
#         print("🚀 Triggering AWS Lambda ETL...")

#         trigger_lambda(file_name)

#         # SAVE AS PARQUET AFTER LAMBDA
#         save_as_parquet(file_name)


#     # =====================================
#     # LARGE FILE → GLUE ETL
#     # =====================================

#     else:

#         print("\n🔄 LARGE FILE DETECTED")

#         # START GLUE JOB DIRECTLY   ← No crawler needed (reads S3 directly)
#         start_glue_job(file_name)


# # =========================================
# # TRIGGER AWS LAMBDA
# # =========================================

# def trigger_lambda(file_name):

#     try:

#         response = lambda_client.invoke(

#             FunctionName="small-file-etl",

#             InvocationType="Event",

#             Payload=json.dumps({

#                 "file_name": file_name,

#                 "raw_bucket": RAW_BUCKET,

#                 "processed_bucket": PROCESSED_BUCKET

#             })
#         )

#         print("✅ Lambda Function Triggered")

#     except Exception as e:

#         print(f"❌ Lambda Trigger Failed: {e}")


# # =========================================
# # START GLUE JOB  (no crawler needed)
# # =========================================

# def start_glue_job(file_name):

#     print("\n🚀 Starting Glue ETL Job...")

#     try:

#         response = glue.start_job_run(

#             JobName=GLUE_JOB_NAME,

#             Arguments={

#                 "--s3_input":
#                     f"s3://{RAW_BUCKET}/uploads/{file_name}",

#                 "--s3_output":
#                     f"s3://{PROCESSED_BUCKET}/processed/"

#             }
#         )

#         job_run_id = response["JobRunId"]

#         print("✅ Glue Job Started")
#         print(f"🆔 Job Run ID: {job_run_id}")

#     except Exception as e:

#         print(f"❌ Glue Job Failed: {e}")


# # =========================================
# # SAVE FILE AS PARQUET TO PROCESSED BUCKET
# # =========================================

# def save_as_parquet(file_name):

#     print("\n💾 Converting & Saving as Parquet...")

#     try:

#         response = s3.get_object(
#             Bucket=RAW_BUCKET,
#             Key=f"uploads/{file_name}"
#         )

#         df = pd.read_csv(io.BytesIO(response["Body"].read()))

#         parquet_buffer = io.BytesIO()

#         df.to_parquet(parquet_buffer, index=False, engine="pyarrow")

#         parquet_buffer.seek(0)

#         parquet_key = f"processed/{file_name.replace('.csv', '.parquet')}"

#         s3.put_object(
#             Bucket=PROCESSED_BUCKET,
#             Key=parquet_key,
#             Body=parquet_buffer.getvalue()
#         )

#         print(f"✅ Parquet Saved: s3://{PROCESSED_BUCKET}/{parquet_key}")
#         print(f"📊 Rows: {len(df)} | Columns: {len(df.columns)}")

#     except Exception as e:

#         print(f"❌ Parquet Save Failed: {e}")




# -----------wait untill is etl job is done -----------------------------
# step3_etl.py

import io
import boto3
import json
import time
import pandas as pd
import io
from config import *


# =========================================
# AWS CLIENTS
# =========================================

s3 = boto3.client("s3",region_name=AWS_REGION)

glue = boto3.client("glue",region_name=AWS_REGION)

lambda_client = boto3.client("lambda",region_name=AWS_REGION)


# =========================================
# MAIN ETL ROUTER
# =========================================

def run_etl(file_name):
    print("\n📏 Checking file size...")
    response = s3.head_object(Bucket=RAW_BUCKET, Key=f"uploads/{file_name}")
    size_mb = response["ContentLength"] / (1024 * 1024)
    print(f"📦 File size: {round(size_mb, 2)} MB")

    # =====================================
    # SMALL FILE → AWS LAMBDA ETL
    # =====================================

    if size_mb < GLUE_THRESHOLD:
        print("\n⚡ SMALL FILE DETECTED")
        print("🚀 Triggering AWS Lambda ETL...")
        trigger_lambda(file_name)
        save_as_csv(file_name)

    # =====================================
    # LARGE FILE → GLUE ETL
    # =====================================

    else:
        print("\n🔄 LARGE FILE DETECTED")
        print("🚀 Starting Glue ETL job...")
        job_run_id = start_glue_job(file_name)
        if job_run_id:
            wait_for_glue_job(job_run_id)


# =========================================
# TRIGGER AWS LAMBDA
# =========================================

def trigger_lambda(file_name):
    try:
        response = lambda_client.invoke(
            FunctionName="small-file-etl",
            InvocationType="Event",
            Payload=json.dumps({
                "file_name": file_name,
                "raw_bucket": RAW_BUCKET,
                "processed_bucket": PROCESSED_BUCKET
            })
        )
        print(f"✅ Lambda function triggered successfully for {file_name}")
        return response
    except Exception as e:
        print(f"❌ Lambda trigger failed: {e}")
        raise

# =========================================
# START GLUE JOB
# =========================================

def start_glue_job(file_name):
    print(f"\n🚀 Starting Glue ETL job for {file_name}")
    try:
        response = glue.start_job_run(
            JobName=GLUE_JOB_NAME,
            Arguments={
                "--s3_input": f"s3://{RAW_BUCKET}/uploads/{file_name}",
                "--s3_output": f"s3://{PROCESSED_BUCKET}/processed/"
            }
        )
        job_run_id = response["JobRunId"]
        print(f"✅ Glue job started: {job_run_id}")
        return job_run_id
    except Exception as e:
        print(f"❌ Glue job failed: {e}")
        return None

# =========================================
# WAIT FOR GLUE JOB TO COMPLETE
# =========================================

def wait_for_glue_job(job_run_id):
    print(f"\n⏳ Waiting for Glue job {job_run_id} to complete...")
    while True:
        response = glue.get_job_run(
            JobName=GLUE_JOB_NAME,
            RunId=job_run_id
        )
        status = response["JobRun"]["JobRunState"]
        print(f"Glue Job Status: {status}")
        if status == "SUCCEEDED":
            print("✅ Glue job completed successfully.")
            break
        elif status in ["FAILED", "ERROR", "TIMEOUT", "STOPPED"]:
            print(f"❌ Glue job failed with status: {status}")
            break
        time.sleep(30)

# =========================================
# SAVE FILE AS CSV TO PROCESSED BUCKET
# =========================================

def save_as_csv(file_name):
    print(f"\n💾 Converting and saving to CSV: {file_name}")
    try:
        response = s3.get_object(
            Bucket=RAW_BUCKET,
            Key=f"uploads/{file_name}"
        )
        df = pd.read_csv(io.BytesIO(response["Body"].read()))

        csv_buffer = io.StringIO()
        df.to_csv(csv_buffer, index=False)

        csv_key = f"processed/{file_name}"
        s3.put_object(
            Bucket=PROCESSED_BUCKET,
            Key=csv_key,
            Body=csv_buffer.getvalue(),
            ContentType='text/csv'
        )
        print(f"✅ CSV saved: s3://{PROCESSED_BUCKET}/{csv_key}")
        print(f"📊 Final dataset: {len(df)} rows, {len(df.columns)} columns")
    except Exception as e:
        print(f"❌ CSV save failed: {e}")
        raise