# from step1_pick_file  import pick_file
# from step2_upload_s3  import upload_to_s3
# from step3_etl        import run_etl
# from step4_quicksight import open_dashboard

# # STEP 1 — Pick CSV file from device
# file_path, file_name = pick_file()

# # STEP 2 — Upload to Raw S3
# upload_to_s3(file_path, file_name)

# # STEP 3 — Check size → Lambda or Glue → Save to Processed S3
# run_etl(file_name)

# # STEP 4 — Open QuickSight Dashboard
# open_dashboard()

# print("\n🎉 Pipeline complete!")


# ----------------------------------try to automate-----------------------------------------
from step1_pick_file  import pick_file
from step2_upload_s3  import upload_to_s3, upload_glue_script
from step3_etl        import run_etl
from step4_quicksight import open_dashboard

# STEP 1 — Pick CSV file from device
file_path, file_name = pick_file()

# STEP 2 — Auto upload latest Glue script + CSV to S3
upload_glue_script()                    # ← always pushes latest glue script
upload_to_s3(file_path, file_name)

# STEP 3 — Check size → Lambda or Glue → Save to Processed S3
run_etl(file_name)

# STEP 4 — Open QuickSight Dashboard
open_dashboard()

print("\n🎉 Pipeline complete!")