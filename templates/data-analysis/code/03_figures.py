"""Step 3: figures. Always use style/plots.py and save with save_figure().

Run from the project folder: uv run code/03_figures.py
"""
# /// script
# dependencies = ["pandas", "pyyaml", "matplotlib"]
# ///
import matplotlib.pyplot as plt
import pandas as pd

from paths import PROCESSED_DIR
from style.plots import save_figure, setup_style

setup_style()

# Example, to replace: the number of rows per processed file.
counts = pd.DataFrame(
    [{"file": f.stem, "rows": len(pd.read_csv(f))} for f in sorted(PROCESSED_DIR.glob("*.csv"))]
)
if counts.empty:
    raise SystemExit("No processed data yet. Run code/01_clean.py first.")
fig, ax = plt.subplots()
ax.bar(counts["file"], counts["rows"])
ax.set_ylim(bottom=0)
ax.set_title("Rows per file")
ax.set_ylabel("Rows")
save_figure(fig, "fig0_rows_per_file", counts)
