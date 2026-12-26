# Data analysis with an AI agent: template

An AI coding agent writes and tests your analysis code on a **synthetic copy** of your data. You run the same code on the real data yourself.

| File or folder | What it is |
| --- | --- |
| `AGENTS.md` | Rules for the agent. Fill in the first line. |
| `config.yaml` | Where the code looks for data and writes results. Two lines to switch to the real data. |
| `describe_data.py` | You run this on the real data, outside the agent. It writes `data/codebook.yaml`: names, types, ranges, no individual values. |
| `data/codebook.yaml` | The description of your data the agent works from. |
| `data/synthetic/` | The fake copy of your data the agent works on. |
| `code/` | `01_clean.py`, `02_analyse.py`, `03_figures.py`, `checks.py`, and `paths.py` (all paths in one place). |
| `style/plots.py` | Your plot style, as code: colours, fonts, and `save_figure()`, which also saves each figure's numbers. |
| `output/` | Figures, the numbers behind them, tables. |
| `notes/` | `analysis_plan.md` (write first), `DECISIONS.md`, `LOG.md`. |

Run any script from this folder with `uv run code/01_clean.py`. Install uv once: https://docs.astral.sh/uv/

Step-by-step instructions: the "Data analysis" page on the course site.
