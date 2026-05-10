# import boto3
# from config import *

# def upload_to_s3(file_path, file_name):
#     # Connect to S3
#     s3 = boto3.client("s3", region_name=AWS_REGION,
#                       aws_access_key_id=AWS_ACCESS_KEY,
#                       aws_secret_access_key=AWS_SECRET_KEY)

#     # Upload CSV to raw bucket
#     s3.upload_file(file_path, RAW_BUCKET, f"uploads/{file_name}")
#     print(f"✅ Uploaded to Raw S3: s3://{RAW_BUCKET}/uploads/{file_name}")

# -----------------------try to upload to s3-----------------------

# import boto3
# from config import *

# s3 = boto3.client("s3", region_name=AWS_REGION,
#                   aws_access_key_id=AWS_ACCESS_KEY,
#                   aws_secret_access_key=AWS_SECRET_KEY)


# # =========================================
# # UPLOAD CSV TO RAW S3
# # =========================================

# def upload_to_s3(file_path, file_name):

#     s3.upload_file(file_path, RAW_BUCKET, f"uploads/{file_name}")

#     print(f"✅ Uploaded to Raw S3: s3://{RAW_BUCKET}/uploads/{file_name}")


# # =========================================
# # AUTO UPLOAD GLUE SCRIPT TO S3
# # =========================================

# def upload_glue_script():

#     print("\n📤 Uploading Latest Glue Script to S3...")

#     try:

#         s3.upload_file(
#             "glue_etl_job.py",                                    # local file
#             f"aws-glue-assets-{AWS_ACCOUNT_ID}-{AWS_REGION}",    # glue bucket
#             "scripts/my-glue-job.py"                              # glue path
#         )

#         print("✅ Glue Script Updated on S3")

#     except Exception as e:

#         print(f"❌ Glue Script Upload Failed: {e}")

# -----------------------------------------------------------------------------

import os
import boto3
from config import *

s3 = boto3.client("s3", region_name=AWS_REGION,
                  aws_access_key_id=AWS_ACCESS_KEY,
                  aws_secret_access_key=AWS_SECRET_KEY)


# =========================================
# UPLOAD CSV TO RAW S3
# =========================================

def upload_to_s3(file_path, file_name):

    s3.upload_file(file_path, RAW_BUCKET, f"uploads/{file_name}")
    print(f"✅ Uploaded to Raw S3: s3://{RAW_BUCKET}/uploads/{file_name}")


# =========================================
# AUTO UPLOAD GLUE SCRIPT TO S3
# =========================================

def upload_glue_script():

    print("\n📤 Uploading Latest Glue Script to S3...")

    try:

        # GET EXACT PATH OF GLUE SCRIPT
        base_dir = os.path.dirname(os.path.abspath(__file__))
        script_path = os.path.join(base_dir, "glue_etl_job.py")

        print(f"Glue script path: {script_path}")

        s3.upload_file(
            script_path,
            f"aws-glue-assets-{AWS_ACCOUNT_ID}-{AWS_REGION}",
            "scripts/my-glue-job.py"
        )

        print("✅ Glue Script Updated on S3")

    except Exception as e:

        print(f"❌ Glue Script Upload Failed: {e}")
        raise