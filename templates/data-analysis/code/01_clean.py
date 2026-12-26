"""Step 1: clean the data. The agent fills this in, one step at a time (walkthrough step 6).

Run from the project folder: uv run code/01_clean.py
"""
# /// script
# dependencies = ["pandas", "pyyaml", "matplotlib", "openpyxl"]
# ///
import pandas as pd

from paths import DATA_DIR, PROCESSED_DIR, data_files, load_table

files = data_files()
if not files:
    raise SystemExit(f"No data files (CSV, Excel, JSON) in {DATA_DIR}. Build the synthetic copy first (walkthrough step 4).")

for f in files:
    df = load_table(f)
    print(f"{f.name}: {len(df)} rows, {df.shape[1]} columns")
    # Cleaning steps go here. Print the number of rows after every filter and merge.
    out = PROCESSED_DIR / f"{f.stem}.csv"  # processed data is always saved as CSV
    df.to_csv(out, index=False)
    print(f"  saved to processed/{out.name}: {len(df)} rows")
