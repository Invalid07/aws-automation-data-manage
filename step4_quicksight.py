
# ===============================================
import json
import boto3
import webbrowser
from config import *

s3 = boto3.client("s3", region_name=AWS_REGION,
                  aws_access_key_id=AWS_ACCESS_KEY,
                  aws_secret_access_key=AWS_SECRET_KEY)

qs = boto3.client("quicksight", region_name=AWS_REGION,
                  aws_access_key_id=AWS_ACCESS_KEY,
                  aws_secret_access_key=AWS_SECRET_KEY)


# =========================================
# UPLOAD MANIFEST FILE TO S3
# =========================================

def upload_manifest():

    print("\n📤 Uploading Manifest to S3...")

    manifest = {
        "fileLocations": [
            {
                "URIPrefixes": [
                    f"s3://{PROCESSED_BUCKET}/processed/"
                ]
            }
        ],
        "globalUploadSettings": {
            "format": "PARQUET"
        }
    }

    s3.put_object(
        Bucket=PROCESSED_BUCKET,
        Key="manifest/quicksight_manifest.json",
        Body=json.dumps(manifest),
        ContentType="application/json"
    )

    manifest_url = f"s3://{PROCESSED_BUCKET}/manifest/quicksight_manifest.json"

    print(f"✅ Manifest Uploaded: {manifest_url}")

    return manifest_url


# =========================================
# OPEN QUICKSIGHT DASHBOARD
# =========================================

def open_dashboard():

    # STEP 1 → UPLOAD MANIFEST
    manifest_url = upload_manifest()

    print(f"\n📋 Use this manifest URL in QuickSight:")
    print(f"👉 {manifest_url}")

    # STEP 2 → OPEN QUICKSIGHT IN BROWSER
    try:

        response = qs.get_dashboard_embed_url(
            AwsAccountId=AWS_ACCOUNT_ID,
            DashboardId=DASHBOARD_ID,
            IdentityType="IAM",
            SessionLifetimeInMinutes=60,
        )

        url = response["EmbedUrl"]
        print("📊 Opening QuickSight Dashboard...")
        webbrowser.open(url)

    except Exception as e:

        # IF NO DASHBOARD YET → OPEN QUICKSIGHT CONSOLE
        print(f"⚠️  No dashboard found: {e}")
        print("📊 Opening QuickSight Console...")
        webbrowser.open("https://quicksight.aws.amazon.com")