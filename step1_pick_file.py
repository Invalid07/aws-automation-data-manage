import tkinter as tk
from tkinter import filedialog
import os

def pick_file():
    # Hide the empty tkinter window
    root = tk.Tk()
    root.withdraw()

    # Open file picker popup
    file_path = filedialog.askopenfilename(
        title="Select CSV file",
        filetypes=[("CSV files", "*.csv")]
    )

    # Exit if no file selected
    if not file_path:
        print("❌ No file selected. Exiting.")
        exit()

    file_name = os.path.basename(file_path)
    print(f"📂 Selected: {file_name}")
    return file_path, file_name
