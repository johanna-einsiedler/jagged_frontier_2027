"""House plot style. Call setup_style() once, save every figure with save_figure().

Make it yours: change the colours, fonts and sizes below, then look at a test figure.
"""
import matplotlib as mpl
import matplotlib.pyplot as plt

# Okabe-Ito palette: safe for the common forms of colour blindness
PALETTE = ["#0072B2", "#E69F00", "#009E73", "#CC79A7", "#56B4E9", "#D55E00", "#999999"]


def setup_style():
    mpl.rcParams.update({
        "axes.prop_cycle": mpl.cycler(color=PALETTE),
        "font.family": "sans-serif",
        "font.sans-serif": ["Helvetica", "Arial", "DejaVu Sans"],  # first one installed wins
        "font.size": 11,
        "axes.titlesize": 13,
        "axes.titleweight": "bold",
        "axes.titlelocation": "left",
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "axes.grid.axis": "y",
        "grid.color": "#e5e5e5",
        "figure.figsize": (7, 4.5),
        "savefig.dpi": 300,
        "savefig.bbox": "tight",
    })


def save_figure(fig, name, data):
    """Save the figure as PNG and PDF, and the plotted numbers as CSV.

    fig:  the matplotlib figure
    name: file name without extension, e.g. "fig1_income_by_region"
    data: a pandas DataFrame with exactly the numbers the figure shows
    """
    from paths import FIG_DIR, FIGDATA_DIR  # code/paths.py
    fig.savefig(FIG_DIR / f"{name}.png")
    fig.savefig(FIG_DIR / f"{name}.pdf")
    data.to_csv(FIGDATA_DIR / f"{name}.csv", index=False)
    plt.close(fig)
    print(f"Saved {name}: figure and its data ({len(data)} rows)")
