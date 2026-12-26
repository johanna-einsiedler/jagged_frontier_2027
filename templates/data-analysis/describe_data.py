# describe_data.py: run this yourself in a terminal, NOT through Codex.
# It reads your real data and writes a description without individual values.
# Usage: uv run describe_data.py ~/research-data/my-study/survey.csv data/codebook.yaml
# Works with .csv, .xlsx/.xls (first sheet) and .json/.jsonl files (nested JSON is flattened).
# /// script
# dependencies = ["pandas", "pyyaml", "openpyxl"]
# ///
import json
import sys

import pandas as pd
import yaml

MIN_COUNT = 5  # categories rarer than this are also listed under "rare", for you to check
MAX_CATEGORY_LENGTH = 40  # answers longer than this (typical length) count as free text

src, out = sys.argv[1], sys.argv[2]


def load(path):
    p = path.lower()
    if p.endswith((".xlsx", ".xls")):
        return pd.read_excel(path)
    if p.endswith(".jsonl"):
        return pd.read_json(path, lines=True)
    if p.endswith(".json"):
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):  # e.g. {"records": [...]}: use the first list inside
            lists = [v for v in data.values() if isinstance(v, list)]
            data = lists[0] if lists else [data]
        return pd.json_normalize(data)
    try:
        return pd.read_csv(path)
    except UnicodeDecodeError:  # e.g. CSV saved by Excel on Windows
        return pd.read_csv(path, encoding="latin-1")


def describe(s):
    v = {"label": "", "missing_share": round(float(s.isna().mean()), 3)}
    if s.isna().all():
        v["type"] = "empty"
        return v
    if pd.api.types.is_datetime64_any_dtype(s):
        x = s.dropna()
        v.update(type="datetime", earliest=str(x.min()), latest=str(x.max()))
        return v
    if pd.api.types.is_numeric_dtype(s):
        x = s.dropna()
        q = x.quantile([0.05, 0.5, 0.95])
        v.update(type="number", whole_numbers=bool((x % 1 == 0).all()),
                 p05=round(float(q[0.05]), 2), median=round(float(q[0.5]), 2),
                 p95=round(float(q[0.95]), 2))
        return v
    x = s.dropna().astype(str)
    counts = x.value_counts()
    if x.str.contains(";").mean() > 0.5:
        # several answers in one cell, e.g. "A;B;C;" (multiple choice or a ranking)
        options = x.str.split(";").explode().str.strip()
        options = options[options != ""].value_counts()
        v.update(type="multiple_choice", separator=";",
                 options={str(k): int(n) for k, n in options.items()})
    elif (counts.size <= 30 and counts.size < 0.8 * len(x)
          and x.str.len().median() <= MAX_CATEGORY_LENGTH):
        # a fixed set of answers that repeat: list them all, flag the rare ones
        v.update(type="category",
                 categories={str(k): int(n) for k, n in counts.items()},
                 rare=[str(k) for k, n in counts.items() if n < MIN_COUNT])
    else:
        # mostly different answers: free text, IDs, names. Only describe, never list.
        v.update(type="text", distinct_values=int(counts.size),
                 typical_length=int(x.str.len().median()))
    return v


df = load(src)
book = {"file": src.split("/")[-1], "rows": len(df),
        "variables": {col: describe(df[col]) for col in df.columns}}
with open(out, "w") as f:
    yaml.safe_dump(book, f, sort_keys=False, allow_unicode=True)
print(f"Wrote {out}: {len(df.columns)} variables.")
print("Read it, fill in each label, and delete anything that says too much before the agent sees it,")
print("for example categories listed under 'rare' that could identify a person.")
