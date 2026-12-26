# Project: [title]. Owner: [your name, field]. I am not a professional programmer.

## How to work with me
- Explain your plan in plain language before writing code. Ask if the question is unclear.
- Work in small steps: one cleaning step, one table or one figure at a time.
- At the end of each session, add three lines to notes/LOG.md: done, open, next.

## Data
- Read data only from the folder in config.yaml. Never look for other data.
- Use only variables listed in data/codebook.yaml. If one seems missing, stop and ask. Never guess a name.
- Report the number of rows after every filter and every merge.

## Analysis
- The main analysis is in notes/analysis_plan.md. Do not change it because of results.
- Do not comment on whether results look good or bad. Never pick a model because it is significant.
- Write every extra model or check you run into notes/DECISIONS.md: what, why, result.
- Tell me before installing any package, and only use packages you know exist.

## Figures
- Always use style/plots.py. Never restyle by hand.
- Save every figure with save_figure(), which also saves the plotted numbers as CSV.

## Before you say a step is done
- Run code/checks.py and show me its output.

## Code conventions
- Get all paths from code/paths.py (DATA_DIR, PROCESSED_DIR, FIG_DIR, FIGDATA_DIR). Never write a path by hand.
- Each script starts with a uv header listing its packages, so `uv run code/<script>.py` works.
