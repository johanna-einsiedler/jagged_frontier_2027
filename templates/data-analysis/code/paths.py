"""All paths in one place. Scripts import from here; never write a path by hand."""
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))  # so scripts can `from style.plots import ...`

_cfg = yaml.safe_load((ROOT / "config.yaml").read_text())


def _resolve(value: str) -> Path:
    p = Path(value).expanduser()
    return p if p.is_absolute() else ROOT / p


DATA_DIR = _resolve(_cfg["data_dir"])
OUTPUT_DIR = _resolve(_cfg["output_dir"])
PROCESSED_DIR = OUTPUT_DIR / "processed"
FIG_DIR = OUTPUT_DIR / "figures"
FIGDATA_DIR = OUTPUT_DIR / "figure_data"
CODEBOOK = ROOT / "data" / "codebook.yaml"

for d in (PROCESSED_DIR, FIG_DIR, FIGDATA_DIR):
    d.mkdir(parents=True, exist_ok=True)

DATA_TYPES = (".csv", ".xlsx", ".xls", ".json", ".jsonl")


def data_files():
    """All data files in DATA_DIR (CSV, Excel, JSON), sorted by name."""
    return sorted(p for p in DATA_DIR.iterdir() if p.suffix.lower() in DATA_TYPES)


def load_table(path):
    """Read a CSV, Excel (first sheet) or JSON file into a data frame."""
    import json
    import pandas as pd
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix in (".xlsx", ".xls"):
        return pd.read_excel(path)
    if suffix == ".jsonl":
        return pd.read_json(path, lines=True)
    if suffix == ".json":
        data = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(data, dict):
            lists = [v for v in data.values() if isinstance(v, list)]
            data = lists[0] if lists else [data]
        return pd.json_normalize(data)
    try:
        return pd.read_csv(path)
    except UnicodeDecodeError:
        return pd.read_csv(path, encoding="latin-1")
