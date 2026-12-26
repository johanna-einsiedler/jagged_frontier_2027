# describe_data.py: run this yourself in a terminal, NOT through Codex.
# It reads your real data and writes a description without individual values.
# Usage: uv run describe_data.py ~/research-data/my-study/survey.csv data/codebook.yaml
# Works with .csv, .xlsx and .xls files (for Excel, the first sheet is read).
# /// script
# dependencies = ["pandas", "pyyaml", "openpyxl"]
# ///
import sys
import pandas as pd
import yaml

MIN_COUNT = 10  # categories rarer than this are not listed by name

src, out = sys.argv[1], sys.argv[2]
if src.lower().endswith((".xlsx", ".xls")):
    df = pd.read_excel(src)
else:
    df = pd.read_csv(src)
book = {"file": src.split("/")[-1], "rows": len(df), "variables": {}}
for col in df.columns:
    s = df[col]
    v = {"label": "", "missing_share": round(float(s.isna().mean()), 3)}
    if pd.api.types.is_numeric_dtype(s):
        x = s.dropna()
        q = x.quantile([0.05, 0.5, 0.95])
        v.update(type="number", whole_numbers=bool((x % 1 == 0).all()),
                 p05=round(float(q[0.05]), 2), median=round(float(q[0.5]), 2),
                 p95=round(float(q[0.95]), 2))
    else:
        counts = s.value_counts()
        common = counts[counts >= MIN_COUNT]
        if s.nunique() <= 30:
            v.update(type="category",
                     categories={str(k): int(n) for k, n in common.items()},
                     rare_values=int(counts[counts < MIN_COUNT].sum()))
        else:
            v.update(type="text", distinct_values=int(s.nunique()))
    if pd.api.types.is_datetime64_any_dtype(s):
        x = s.dropna()
        v = {"label": "", "missing_share": v["missing_share"], "type": "datetime",
             "earliest": str(x.min()), "latest": str(x.max())}
    book["variables"][col] = v
with open(out, "w") as f:
    yaml.safe_dump(book, f, sort_keys=False, allow_unicode=True)
print(f"Wrote {out}: {len(df.columns)} variables.")
print("Read it, fill in each label, and delete anything that says too much before the agent sees it.")
