---
title: "Personal data analysis environment"
---

# Personal data analysis environment

Set up a folder where an AI coding agent helps you clean data, run analyses and make figures in your own style, without ever seeing your real data.

**You need:** a laptop, the ChatGPT desktop app with a free account (for Codex), the language you analyse data in (Python, R or another), and optionally a dataset you work with. This tutorial uses Codex on the free plan; other agents work with small changes, see [Other setups](#other-setups) at the end. The examples use Python file names; in another language the steps stay the same and the agent writes the scripts in your language.

This workflow assumes that you are working on a dataset that can or should not be accessed by an agent (e.g. because it contains sensitive information or is stored on a server without internet access) and creates synthetic data for the agent. If you are comfortable sharing your data with an AI, you can just skip those steps and use your original data in place of the synthetic one.

**What to know before you start:**

1. **Free Codex can get to the limit rather quickly.** For this tutorial, keep the requests small: e.g. one cleaning step, one figure.
2. **The rules in `AGENTS.md` are requests, not locks.** Only the settings in step 2 actually stop the agent from reading a folder.

## 1 · Set up two folders

The real data and the agent’s workspace live in **separate places**. The agent only ever opens the project folder.

<div class="do" markdown="1">

1. Create a folder for the real data **outside** the project, for example `~/research-data/my-study/`. Copy your dataset there.
2. [Download the template](downloads/data-analysis.zip) and unzip it as your project folder, for example `~/projects/my-study/`:

```text
my-study/
├── AGENTS.md            rules for the agent (step 3)
├── config.yaml          where the code looks for data
├── data/
│   ├── codebook.yaml    description of your data, no values (step 4)
│   └── synthetic/       the fake copy the agent works on
├── code/                01_clean.py, 02_analyse.py, 03_figures.py
├── style/               your plot style (step 5)
├── output/
│   ├── figures/
│   └── figure_data/     the numbers behind every figure, as CSV
└── notes/
    ├── analysis_plan.md what you plan to test, written before you look at results
    ├── DECISIONS.md     every choice the agent made, and why
    └── LOG.md           what happened in each session
```

3. In `config.yaml`, two lines point to the synthetic copy and the project’s output folder: `data_dir: data/synthetic` and `output_dir: output`. All code reads its paths from these two lines, which is how the same code later runs on the real data.
4. Write `notes/analysis_plan.md` now, in a few lines: your question, your main variables, the main comparison or model. The agent must not change this plan because of results.

</div>

## 2 · Open Codex on the project folder only

In its default mode, Codex edits files only inside the project folder and has no internet for the commands it runs. But it can still **read** files elsewhere on your computer. One setting closes that gap.

<div class="do" markdown="1">

1. In the ChatGPT desktop app, switch to **Codex** and add `my-study/` as a project. Keep the default permissions (“workspace”). Don’t choose full access.
2. Add a rule to Codex’s settings file that hides your data folder:
   - **Go to your home folder and find `.codex`.** It is hidden. In Finder, press **Cmd + Shift + G**, type `~/.codex` and press Enter. (Cmd + Shift + . shows hidden folders in any Finder window.) If the folder doesn’t exist yet, create it and the file in Terminal: `mkdir -p ~/.codex && touch ~/.codex/config.toml`.
   - **Open `config.toml`** with a text editor: right-click → Open With → TextEdit, or in Terminal `open -e ~/.codex/config.toml`. Keep everything that is already in it.
   - **At the very top**, above the first line in \[square brackets\], add: `default_permissions = "research-data"`
   - **At the end**, add the block below. All three parts are needed: without the `extends` line, Codex can’t open any chat. The first rule hides your data folder (write its real location); the second hides any folder called `research-data` inside the project, in case it ends up there by mistake.
   - **Delete** any line that starts with `sandbox_mode` (it switches the rules off), then save.

```toml
# at the very top of the file:
default_permissions = "research-data"

# at the end of the file:
[permissions.research-data]
description = "Workspace editing with research data hidden"
extends = ":workspace"

[permissions.research-data.filesystem]
"~/research-data" = "deny"

[permissions.research-data.filesystem.":workspace_roots"]
"**/research-data/**" = "deny"
```

3. Quit Codex completely (Cmd + Q), reopen it, open my-study and test it: ask “List the files in \~/research-data.” It should fail with “Operation not permitted”. Then ask about a file in my-study: that must still work. If TextEdit turned the straight quotes into curly ones, Codex can’t read the file: switch off Edit → Substitutions → Smart Quotes and paste again.
4. Check your ChatGPT data controls: decide whether your chats may be used for training.

</div>

<div class="check" markdown="1">

- If the test in 3 does **not** fail, do not continue with real data. Check that the data is outside `my-study`, that the path in the rule is its real location, and that there is no `sandbox_mode` line. If Codex can’t start a chat at all (“failed to load AGENTS.md … Operation not permitted”), the `[permissions.research-data]` part with `extends` is missing.
- Never paste real data, or answers computed from it, into the chat.

</div>

## 3 · Fill in AGENTS.md

Codex reads `AGENTS.md` at the start of every session. Keep it short.

<div class="do" markdown="1">

Replace the two brackets at the top, then read the rules and delete any you disagree with or add new rules.

```text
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
```

</div>

## 4 · Make a synthetic copy of your data

The agent never needs your real data to write good code. It needs to know what the data **looks like**: the variable names, types, ranges and categories. If you describe the data yourself, the agent can build a fake dataset with the same shape.

<div class="do" markdown="1">

1. **Describe the real data.** The template’s `describe_data.py` is a python script that writes `data/codebook.yaml`, noting  for each variable its type, share missing, typical range (5th percentile, median, 95th percentile) and the answer categories with their counts (categories with fewer than five answers are also listed under rare, for you to check). It works with CSV, Excel and JSON files. You can run it from the terminal:

```bash
uv run describe_data.py ~/research-data/my-study/survey.csv data/codebook.yaml
```

2. **Read `codebook.yaml`**  Fill in the empty `label` for each variable (what it means, its unit). Delete anything that still says too much, for example a category under rare that points to one person (a small department, an unusual job title). Free-text answers are never listed, only how many there are and how long they typically are.
3. **Let the agent build the synthetic copy.** In Codex, paste:

```text
Read data/codebook.yaml. Write code/00_make_synthetic.py that creates a fake version of this dataset and saves it as data/synthetic/synthetic_data, with the same file type as the original (e.g. synthetic_data.xlsx), the same columns and types, the same categories, the same share of missing values and roughly the same ranges, and as many rows as in the codebook. For multiple_choice columns, combine some of the listed options with the separator. For text columns, write short invented answers that fit the question in the column name, never placeholders like "response 01". Draw each column on its own; the fake data does not need to keep relationships between variables. Set a seed. Run it and show me the first rows and a summary next to the codebook.
```

</div>

<div class="check" markdown="1">

- Compare the summary with your codebook: same columns, plausible ranges, missing values where expected.
- Results on the synthetic data mean nothing: the relationships are random by design. The fake data is there so the code runs, not so the numbers are right.

</div>

## 5 · Give it your plot style as code

A style written as prose (“use muted colours, no top border”) drifts from session to session: the agent reinvents it each time. A style written as **code that the agent calls** stays the same.

<div class="do" markdown="1">

1. Open `style/plots.py` in the template. It sets the colours (a colour-blind-safe palette), fonts, grid and size, and has one function, `save_figure(fig, name, data)`, that saves the figure as PNG and PDF **and the plotted numbers as a CSV** in `output/figure_data/`.
2. Make it yours: ask Codex “Change style/plots.py so figures look like \[describe or attach a figure you like\]. Keep the palette colour-blind safe and keep save\_figure.” Then look at the test figure it makes.

</div>

<div class="check" markdown="1">

- Ask Codex to produce some plots of your data and check whether they correspond to your style. Otherwise ask it to adjust the plot script.

</div>

## 6 · First analysis on the synthetic data

<div class="do" markdown="1">

1. Paste one request at a time, for example:
   - “Read notes/analysis\_plan.md and data/codebook.yaml. Plan code/01\_clean.py: which steps, which variables. Show me the plan first.”
   - “Write code/02\_analyse.py for the main model in the analysis plan. Report N at every step.”
   - “Make the figure for the main result with style/plots.py.”
2. Read each plan before you say “ok”. The plan is where you catch a wrong variable or a wrong comparison.
3. At the end of each session, check that `notes/LOG.md` and `notes/DECISIONS.md` were updated.

</div>

## 7 · Run the code on the real data yourself

The code was written and tested on fake data. Now **you** run it on the real data, outside Codex, so the agent never sees the results.

<div class="do" markdown="1">

1. Close Codex.
2. In `config.yaml`, change the two lines: `data_dir: ~/research-data/my-study` and `output_dir: ~/research-data/my-study/output`.
3. In a terminal, in the project folder, run the scripts in order:

```bash
uv run code/01_clean.py
uv run code/02_analyse.py
uv run code/03_figures.py
uv run code/checks.py
```

4. Read the output of `checks.py` and look at the figures.
5. Set both lines in `config.yaml` back to `data/synthetic` and `output` before you open Codex again.

</div>

<div class="check" markdown="1">

- If a script fails on the real data, ask Codex about the **error message**, not the data.
- An error that only appears on the real data usually means the codebook missed something, for example a category or a missing-value code. Add it to `codebook.yaml` and rebuild the synthetic copy.

</div>

## Other setups

The folder, `AGENTS.md`, the synthetic copy and the checks work with any of these. Only step 2 (opening the folder and hiding the data) changes.

| Setup | Cost | Good for | Note |
| --- | --- | --- | --- |
| **Codex** (ChatGPT app, CLI, VS Code) | Free plan for quick tasks; more with Plus | This tutorial | Reads `AGENTS.md` by itself |
| **Claude Code** (terminal, VS Code, Claude desktop) | Paid plans only (Pro and up) | The setup most economists write about | Reads `CLAUDE.md`: put one line in it, `@AGENTS.md`, to reuse the same rules. Hide the data folder with a deny rule in its permission settings |
| **Posit Assistant** (Positron or RStudio) | Free with your own model key, or Posit AI Pass | R users; it sees your data frames and plots live | Seeing live data frames is the opposite of hiding the data: use it only with synthetic or public data |
| **marimo + marimo-pair** | Free and open source; you still need a model | Python notebooks the agent edits live | Each notebook is a plain `.py` file that carries its own environment |
| **GitHub Copilot** (VS Code, Positron) | Copilot Free with small quotas; free for students | Inline suggestions while you write code yourself | Check the quotas when you start: they changed during 2026 |
| **Local model** (Ollama or LM Studio, with OpenCode) | Free, needs a strong laptop | Data that must not leave your computer | Noticeably weaker than cloud models; a UCL benchmark found the best open model fully solved 75% of 20 data-preparation tasks |

Gemini CLI no longer has a free personal tier (since June 2026); many older guides that say it does are out of date.

### Keeping your data away from other agents

Every tool has its own settings, and each covers only that tool. Set them up for every tool you use, and test each one the way step 2 tests Codex.

- **Claude Code:** the same idea in Claude’s settings file. Go to your home folder and find the hidden folder `.claude` (Finder: **Cmd + Shift + G**, type `~/.claude`, Enter). Open `settings.json` with a text editor, or create it if it’s missing (Terminal: `mkdir -p ~/.claude && touch ~/.claude/settings.json`). If the file is empty, paste the block below. If it already has a `"permissions"` part, add the two `deny` lines to it instead of pasting a second one. `//**/research-data/**` means any folder called `research-data` anywhere on your computer, so one rule covers every project. Restart Claude Code and test it the same way as in step 2.

```json
{
  "permissions": {
    "deny": ["Read(//**/research-data/**)", "Edit(//**/research-data/**)"],
    "blockReadsOutsideWorkingDirectories": true
  }
}
```

- These rules cover Claude’s own file tools and simple commands like `cat`, but not a Python or R script that opens files itself. For that, also switch on its sandbox (and the setting that stops it retrying outside the sandbox). Test it the same way as in step 2.
- **GitHub Copilot (VS Code, Positron):** open only the project folder, never a folder that contains the data, and do not let it run terminal commands without asking you.
- **Posit Assistant:** it sees whatever is loaded in your R session. Never load real data in a session where the assistant is switched on.
- **marimo:** the notebook runs as you and can open any file. Keep the data out of reach through `config.yaml` and the folder rules, not the notebook.
- **Local model (Ollama or LM Studio, with OpenCode):** the data does not leave your computer, but the agent can still read and run anything. Set OpenCode to ask before it edits files or runs commands.

## Sources

**From people who work this way** (first-hand write-ups):

- Paul Goldsmith-Pinkham, [Getting started with Claude Code: a researcher’s setup guide](https://paulgp.substack.com/p/getting-started-with-claude-code) (Mar 2026) and [Integration and collaboration in AI research work](https://paulgp.substack.com/p/integration-and-collaboration-in) (Jul 2026): DECISIONS.md, LOG.md, row counts at every step, “verification debt”
- Scott Cunningham, [Claude Code series](https://causalinf.substack.com/s/claude-code) and [MixtapeTools](https://github.com/scunning1975/MixtapeTools): instruction-file template, a fresh-session “referee” audit
- Pedro Sant’Anna, [claude-code-my-workflow](https://github.com/pedrohcgs/claude-code-my-workflow) (Codex port: [codex-my-workflow](https://github.com/jakerbrown/codex-my-workflow))
- Bogdan Popescu, [Agentic AI for Social Science Research](https://bgpopescu.net/teaching/agentic/): a line-by-line research instruction file, including saving the data behind every figure
- Simon Willison, [Coding agents for data analysis](https://simonwillison.net/2026/Mar/16/coding-agents-for-data-analysis/) (NICAR workshop, Mar 2026)
- Eric J. Ma, [Agent-assisted data science with marimo notebooks](https://ericmjl.github.io/blog/2026/10/14/agent-assisted-data-science-with-marimo/) (Oct 2026)
- Satyajit Ghana, [figures4papers: a house style, audited against its own figures](https://ai.satyajit.si/articles/figures4papers) (Sep 2026): why a plot style should be code, not prose
- Andrew Heiss, [AI usage page](https://www.andrewheiss.com/ai/): simulated data, invented package names, friction by design

**Evidence on risks:**

- Alizadeh et al., [AI coding agents can reproduce social science findings](https://arxiv.org/pdf/2606.11447) (2026): agents can be nudged toward confirmatory specification search
- Lyttelton, Massenkoff & Wilmers, [Can coding agents accelerate social science?](https://www.anthropic.com/research/social-science-rct) (Anthropic RCT, Dec 2026): more projects started, not more papers finished
- Nixon et al., [Agentic coding without the cloud](https://arxiv.org/pdf/2607.21482) (UCL, 2026): local open models for data preparation

**Tool facts** (checked 26 Dec 2026; plans change often):

- Codex sandbox and permission profiles: [Sandboxing](https://developers.openai.com/codex/concepts/sandboxing), [Permissions](https://learn.chatgpt.com/docs/permissions), [Approvals and security](https://developers.openai.com/codex/agent-approvals-security)
- Codex in ChatGPT plans: [OpenAI Help](https://help.openai.com/articles/11369540)
- Posit Assistant: [Posit AI Pass](https://posit.co/blog/posit-ai-now-posit-ai-pass); Gemini CLI: [README](https://github.com/google-gemini/gemini-cli/blob/main/README.md)
