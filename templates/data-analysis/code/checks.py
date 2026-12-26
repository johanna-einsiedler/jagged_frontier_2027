"""Checks to run before any step counts as done. Run: uv run code/checks.py

Add your own checks at the bottom, e.g. expected row counts or plausible ranges.
"""
# /// script
# dependencies = ["pandas", "pyyaml", "matplotlib"]
# ///
import sys

import pandas as pd
import yaml

from paths import CODEBOOK, DATA_DIR, FIG_DIR, FIGDATA_DIR, PROCESSED_DIR

problems = []


def check(ok, message):
    print(("ok    " if ok else "FAIL  ") + message)
    if not ok:
        problems.append(message)


print(f"Data folder:   {DATA_DIR}")
print(f"Output folder: {PROCESSED_DIR.parent}\n")

# 1. The codebook exists and describes the data
book = yaml.safe_load(CODEBOOK.read_text()) or {}
variables = set((book.get("variables") or {}).keys())
check(bool(variables), "codebook.yaml lists variables")

data_files = sorted(DATA_DIR.glob("*.csv"))
check(bool(data_files), f"{len(data_files)} data file(s) found")
for f in data_files:
    df = pd.read_csv(f)
    print(f"      {f.name}: {len(df)} rows")
    unknown = sorted(set(df.columns) - variables)
    check(not unknown, f"{f.name}: every column is in the codebook" + (f" (not: {unknown})" if unknown else ""))
    if book.get("rows") and f.name == book.get("file"):
        check(len(df) == book["rows"], f"{f.name}: {len(df)} rows, codebook says {book['rows']}")

# 2. Processed files: row counts, no fully duplicated rows
for f in sorted(PROCESSED_DIR.glob("*.csv")):
    df = pd.read_csv(f)
    dups = int(df.duplicated().sum())
    check(dups == 0, f"processed/{f.name}: {len(df)} rows, {dups} duplicated")

# 3. Every figure has its numbers saved next to it
for png in sorted(FIG_DIR.glob("*.png")):
    check((FIGDATA_DIR / f"{png.stem}.csv").exists(), f"figure {png.name} has its data CSV")

# Your own checks go here.

print()
if problems:
    print(f"{len(problems)} problem(s). Fix them before you continue.")
    sys.exit(1)
print("All checks passed.")
