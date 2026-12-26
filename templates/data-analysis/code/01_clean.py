"""Step 1: clean the data. The agent fills this in, one step at a time (walkthrough step 6).

Run from the project folder: uv run code/01_clean.py
"""
# /// script
# dependencies = ["pandas", "pyyaml", "matplotlib"]
# ///
import pandas as pd

from paths import DATA_DIR, PROCESSED_DIR

files = sorted(DATA_DIR.glob("*.csv"))
if not files:
    raise SystemExit(f"No CSV files in {DATA_DIR}. Build the synthetic copy first (walkthrough step 4).")

for f in files:
    df = pd.read_csv(f)
    print(f"{f.name}: {len(df)} rows, {df.shape[1]} columns")
    # Cleaning steps go here. Print the number of rows after every filter and merge.
    df.to_csv(PROCESSED_DIR / f.name, index=False)
    print(f"  saved to processed/{f.name}: {len(df)} rows")
