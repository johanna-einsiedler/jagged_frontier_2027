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
