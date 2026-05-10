# 🚀 AWS Automated Analytics Pipeline

<div align="center">

![AWS](https://img.shields.io/badge/AWS-Cloud-orange?style=for-the-badge\&logo=amazonaws)
![Python](https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge\&logo=python)
![Glue](https://img.shields.io/badge/AWS_Glue-ETL-yellow?style=for-the-badge)
![Lambda](https://img.shields.io/badge/AWS_Lambda-Serverless-orange?style=for-the-badge\&logo=awslambda)
![QuickSight](https://img.shields.io/badge/QuickSight-Analytics-green?style=for-the-badge)

### ⚡ Fully Automated Cloud-Native Analytics Pipeline

Upload → Process → Clean → Analyze → Visualize

</div>

---

## ✨ Key Highlights

✅ Automated File Upload Pipeline
✅ Smart Routing Based on File Size
✅ Serverless Lambda ETL
✅ Distributed Glue Spark Processing
✅ Automated Schema Detection
✅ Glue Data Catalog Integration
✅ S3 Data Lake Architecture
✅ QuickSight Dashboard Automation
✅ Production-Style Cloud Workflow

---

# 📌 AWS Automated Analytics Pipeline

## Project Overview

This project is a fully automated AWS-based analytics pipeline that:

* Uploads files from a local system to Amazon S3
* Automatically detects file size
* Routes small files to AWS Lambda ETL
* Routes large files to AWS Glue Spark ETL
* Cleans and processes data
* Stores processed data in Amazon S3
* Uses AWS Glue Crawler and Glue Data Catalog
* Connects processed data to Amazon QuickSight
* Generates dashboard visualizations automatically

---

# 🏗️ Final Architecture

```text
<img width="1122" height="1402" alt="image" src="https://github.com/user-attachments/assets/edce2c09-2fa6-4e34-9d81-86354d76b7bb" />

╔══════════════════════════════════════════════════════════════╗
║              AWS DATA PROCESSING PIPELINE                   ║
║         From File Upload to Business Insights               ║
╚══════════════════════════════════════════════════════════════╝


        ┌───────────────────────────────┐
        │ 📂 Upload File From Device   │
        └──────────────┬────────────────┘
                       │
                       ▼
        ┌───────────────────────────────┐
        │ ☁️  Amazon S3 Raw Bucket      │
        │ Store uploaded raw dataset    │
        └──────────────┬────────────────┘
                       │
                       ▼
        ┌───────────────────────────────┐
        │ 📏 File Size Check            │
        │ Determine processing path     │
        └──────────────┬────────────────┘
                       │
         ┌─────────────┴─────────────┐
         │                           │
         ▼                           ▼

╔══════════════════════╗    ╔══════════════════════════════╗
║      SMALL FILE      ║    ║          LARGE FILE         ║
╠══════════════════════╣    ╠══════════════════════════════╣
║ ⚡ AWS Lambda ETL    ║    ║ 🔍 AWS Glue Crawler         ║
║ Fast lightweight     ║    ║ Scan & detect schema        ║
║ transformation       ║    ╠══════════════════════════════╣
║                      ║    ║ 📚 Glue Data Catalog        ║
║                      ║    ║ Store metadata & schema     ║
║                      ║    ╠══════════════════════════════╣
║                      ║    ║ ⚙️ Glue Spark ETL           ║
║                      ║    ║ Large-scale data processing ║
╚════════════╤═════════╝    ╚══════════════╤═══════════════╝
             │                              │
             └──────────────┬───────────────┘
                            │
                            ▼

        ┌───────────────────────────────┐
        │ ☁️  Processed S3 Bucket       │
        │ Cleaned & transformed data    │
        └──────────────┬────────────────┘
                       │
                       ▼
        ┌───────────────────────────────┐
        │ 📊 Amazon QuickSight          │
        │ Analytics & Visualization     │
        └──────────────┬────────────────┘
                       │
                       ▼
        ┌───────────────────────────────┐
        │ 📈 Dashboard Visualization    │
        │ Interactive business insights │
        └───────────────────────────────┘

╔══════════════════════════════════════════════════════════════╗
║                         FEATURES                            ║
╠══════════════════════════════════════════════════════════════╣
║ ✔ Automated ETL Pipeline                                    ║
║ ✔ Serverless Architecture                                   ║
║ ✔ Scalable Big Data Processing                              ║
║ ✔ AWS Native Analytics Workflow                             ║
║ ✔ Real-Time Dashboard Integration                           ║
╚══════════════════════════════════════════════════════════════╝

```

---

# 🛠️ Technologies Used

| Service               | Purpose                        |
| --------------------- | ------------------------------ |
| Amazon S3             | Raw and processed data storage |
| AWS Lambda            | ETL for small files            |
| AWS Glue Crawler      | Schema discovery               |
| AWS Glue Data Catalog | Metadata management            |
| AWS Glue Spark ETL    | Large-scale ETL processing     |
| Amazon QuickSight     | Dashboard and analytics        |
| Python                | Backend automation             |
| Pandas                | Data cleaning                  |
| PySpark               | Distributed ETL                |
| Boto3                 | AWS SDK for Python             |

---

# 🔄 Project Workflow

## 📤 Step 1 — Upload File

User selects a CSV file from local system.

Example:

```text
weather_data.csv
```

The file is uploaded into:

```text
s3://<raw-bucket>/uploads/
```

---

# 📏 Step 2 — File Size Detection

The pipeline checks file size automatically.

Logic:

* Small file → Lambda ETL
* Large file → Glue ETL

---

# ⚡ Step 3 — Small File Processing (Lambda)

Small datasets are processed using AWS Lambda.

### ETL Operations

* Remove duplicate rows
* Handle missing values
* Clean column names
* Add processing timestamp
* Save cleaned data into processed S3 bucket

### Processed File Path

```text
s3://<processed-bucket>/processed/csv/
```

---

# 🔥 Step 4 — Large File Processing (Glue)

Large datasets are processed using AWS Glue Spark ETL.

## Glue Workflow

```text
Glue Crawler
      ↓
Glue Data Catalog
      ↓
Glue Spark ETL
```

### Glue ETL Operations

* Remove duplicate rows
* Handle missing values
* Spark-based transformations
* Convert output into Parquet format
* Store optimized files into S3

### Processed File Path

```text
s3://<processed-bucket>/processed/parquet/
```

---

# 🧹 Data Cleaning Logic

## Numeric Columns

| Condition            | Action             |
| -------------------- | ------------------ |
| Missing values < 1%  | Fill using average |
| Missing values >= 1% | Drop rows          |

## String Columns

| Condition              | Action    |
| ---------------------- | --------- |
| Missing values present | Drop rows |

## Duplicate Rows

Duplicate rows are removed automatically.

---

# 🪣 S3 Bucket Structure

## Raw Bucket

```text
s3://raw-bucket/uploads/
```

Stores:

* Original uploaded files

---

## Processed Bucket

```text
s3://processed-bucket/processed/
```

Stores:

* Cleaned CSV files
* Parquet files
* ETL output

---

# 📊 QuickSight Integration

Processed data is connected to Amazon QuickSight for dashboard creation.

## QuickSight Workflow

```text
Processed S3 Bucket
        ↓
QuickSight Dataset
        ↓
Dashboard
        ↓
Browser Opens Automatically
```

---

# Manifest File Example

## CSV Manifest

```json
{
    "fileLocations": [
        {
            "URIPrefixes": [
                "s3://your-bucket/processed/csv/"
            ]
        }
    ],
    "globalUploadSettings": {
        "format": "CSV",
        "delimiter": ",",
        "containsHeader": "true"
    }
}
```

---

## Parquet Manifest

```json
{
    "fileLocations": [
        {
            "URIPrefixes": [
                "s3://your-bucket/processed/parquet/"
            ]
        }
    ],
    "globalUploadSettings": {
        "format": "PARQUET"
    }
}
```

---

# ☁️ AWS Services Configuration

## Required AWS Services

* Amazon S3
* AWS Lambda
* AWS Glue
* Amazon QuickSight
* IAM

---

# Required IAM Permissions

The IAM user/role should have access to:

* S3
* Lambda
* Glue
* QuickSight
* CloudWatch Logs

---

# 🕷️ Glue Components

## Glue Crawler

Purpose:

* Automatically detects schema
* Creates tables in Glue Catalog

---

## Glue Data Catalog

Stores:

* Table metadata
* Schema information
* Dataset structure

---

## Glue Spark ETL

Handles:

* Large-scale distributed processing
* ETL transformations
* Parquet generation

---

# 📈 QuickSight Dashboard

Dashboard provides:

* KPI visualizations
* Bar charts
* Line charts
* Pie charts
* Analytics dashboards

---

# 🌟 Features

* Automated ETL routing
* Event-driven architecture
* Scalable Spark processing
* Serverless ETL
* Automated schema detection
* Dashboard automation
* Data cleaning pipeline
* Cloud-native analytics workflow

---

# 🚀 Future Improvements

* Real-time streaming pipeline
* Athena integration
* Redshift warehouse integration
* Airflow orchestration
* ML model integration
* Notification system
* Automated monitoring

---

# 🎯 Project Benefits

* Reduces manual ETL effort
* Handles both small and large files
* Scalable architecture
* Cost-efficient cloud processing
* Production-style analytics workflow
* Easy dashboard integration

---

# 👨‍💻 Author

---

<div align="center">

### ⭐ If you like this project, consider giving it a star on GitHub ⭐

Built with AWS Cloud Services, Python, Glue Spark ETL, Lambda and QuickSight.

</div>

---

# 👨‍💻 Author

Vikas Yadav

AWS Automation Analytics Pipeline Project
