import io
import json
import boto3
import pandas as pd

# ==================================================
# AWS CLIENT
# ==================================================

s3 = boto3.client("s3")


# ==================================================
# LAMBDA HANDLER
# ==================================================

def lambda_handler(event, context):

    # ──────────────────────────────────────────────
    # GET PARAMETERS FROM EVENT
    # ──────────────────────────────────────────────

    file_name        = event["file_name"]
    raw_bucket       = event["raw_bucket"]
    processed_bucket = event["processed_bucket"]

    print(f"📥 Reading file: {file_name}")
    print(f"📂 Raw Bucket: {raw_bucket}")
    print(f"📂 Processed Bucket: {processed_bucket}")


    # ──────────────────────────────────────────────
    # READ CSV FROM RAW S3 BUCKET
    # ──────────────────────────────────────────────

    response = s3.get_object(
        Bucket=raw_bucket,
        Key=f"uploads/{file_name}"
    )

    df = pd.read_csv(io.BytesIO(response["Body"].read()))
    print(f"✅ Total Rows Before ETL: {len(df)}")


    # ──────────────────────────────────────────────
    # REMOVE DUPLICATE ROWS
    # ──────────────────────────────────────────────

    print("🧹 Removing duplicate rows...")
    df = df.drop_duplicates()
    print(f"✅ Rows After Duplicate Removal: {len(df)}")

    # ──────────────────────────────────────────────
    # HANDLE MISSING VALUES
    # ──────────────────────────────────────────────

    print("⚙️ Handling missing values...")
    total_rows = len(df)
    numeric_types = ["int64", "float64", "int32", "float32"]
    for column_name in df.columns:
        dtype = str(df[column_name].dtype)
        null_count = df[column_name].isnull().sum()
        missing_percent = (null_count / total_rows) * 100
        print(f"Column: {column_name} | Missing: {round(missing_percent, 2)}%")


        # ==========================================
        # NUMERIC COLUMNS
        # ==========================================

        if dtype in numeric_types:
            # If missing value < 1% → fill with mean
            if missing_percent < 1:
                avg_value = df[column_name].mean()
                print(f"➡ Filling nulls in {column_name} using average")
                df[column_name] = df[column_name].fillna(avg_value)
            # If missing value >= 1% → drop rows
            else:
                print(f"➡ Dropping rows with nulls in {column_name}")
                df = df[df[column_name].notna()]

        # ==========================================
        # STRING / OTHER COLUMNS
        # ==========================================

        else:
            if missing_percent > 0:
                print(f"➡ Dropping rows with nulls in {column_name}")
                df = df[df[column_name].notna()]
    print(f"✅ Final Rows After ETL: {len(df)}")


    # ──────────────────────────────────────────────
    # SAVE CLEAN DATA AS PARQUET TO PROCESSED BUCKET
    # ──────────────────────────────────────────────

    print("💾 Saving processed data to S3...")
    parquet_buffer = io.BytesIO()
    df.to_parquet(parquet_buffer, index=False, engine="pyarrow")
    parquet_buffer.seek(0)
    parquet_key = f"processed/{file_name.replace('.csv', '.parquet')}"
    s3.put_object(
        Bucket=processed_bucket,
        Key=parquet_key,
        Body=parquet_buffer.getvalue()
    )

    print(f"✅ Processed Data Saved Successfully")
    print(f"📍 s3://{processed_bucket}/{parquet_key}")

    print("🎉 Lambda ETL Job Completed Successfully")

    return {
        "statusCode": 200,
        "body": json.dumps({
            "file_name":  file_name,
            "rows":       len(df),
            "s3_path":    f"s3://{processed_bucket}/{parquet_key}"
        })
    }