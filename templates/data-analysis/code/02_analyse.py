"""Step 2: the main analysis from notes/analysis_plan.md. The agent fills this in.

Run from the project folder: uv run code/02_analyse.py
"""
# /// script
# dependencies = ["pandas", "pyyaml", "matplotlib"]
# ///
import pandas as pd

from paths import OUTPUT_DIR, PROCESSED_DIR

for f in sorted(PROCESSED_DIR.glob("*.csv")):
    df = pd.read_csv(f)
    print(f"{f.name}: {len(df)} rows")
    # The main model goes here, exactly as in notes/analysis_plan.md.
    # Save results as tables in OUTPUT_DIR / "tables".
