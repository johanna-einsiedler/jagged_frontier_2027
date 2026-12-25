---
title: "Walkthrough: build your project management assistant"
status: draft — being tested step by step
last_checked: 2026-12-25
---

# Walkthrough: build your project management assistant

You will end up with one folder on your own computer that holds everything an AI assistant needs to know about one of your projects: what it is, where it stands, and the prompts you reuse every week. The AI only ever works on that folder or on copies of it, so you can switch tools without rebuilding anything.

**Time:** about 2 hours. **You need:** a laptop, one of the desktop apps (ChatGPT, Claude or Gemini) with at least a free account, and 2–4 short documents about a project of yours (a proposal or summary, some notes). Only use public, synthetic or your own non-sensitive material.

<!-- EDITING NOTE: sections marked TODO are not yet tested in the run-through. Remove the marker once a step has been done for real. -->

## 1 · Choose your use case (15 min)

The setup pays off for a project that keeps going and keeps changing. Before you install anything, pick one.

**A good use case**

- **runs for weeks or months**, so the folder is useful again next week;
- **has moving parts:** other people, deadlines, decisions, incoming messages;
- **already has some writing:** a plan, notes, an email you sent, enough for 2–4 short documents;
- **can be shared with an AI tool:** your own non-sensitive material, or something you can anonymise or make synthetic;
- **fits on one page** when you describe it.

**Less suitable:** one-off tasks (a single email), projects that are finished, and anything built on confidential data, participant data or colleagues' messages.

**Guiding questions.** Answer them in a few lines each:

1. Which project currently lives in your head, your inbox and scattered notes?
2. When did you last lose track of it: a forgotten decision, a missed deadline, a task nobody owned?
3. Who else is involved, and how do updates reach you (meetings, email, chat)?
4. What is the next deadline, and what has to happen before it?
5. Which documents describe the project today? Which 2–4 could go into a folder?
6. Would you paste those documents into an AI tool? If not, what can you leave out or replace?
7. If a dashboard of this project existed, what would you want to see on it every Monday?

Typical choices: a thesis chapter, a paper with co-authors, a grant application, a course you teach or assist, a workshop you organise, a round of data collection.

**Output:** save your answers as `sources/00_use-case.md`. It becomes your first source.

TODO: worked example (course preparation) to show here.

## 2 · Setup (15 min)

1. **Download the template** ([project-management.zip](downloads/project-management.zip)), unzip it, and rename the folder after your project, e.g. `thesis-ch3`.
2. **Install one desktop app** (see the table) and sign in.
3. **Privacy:** check your tool's data controls and decide whether your chats may be used for training.

| Track | Install | Folder access | Cost |
| --- | --- | --- | --- |
| **A · ChatGPT / Codex** | ChatGPT desktop app (macOS, Windows), switch to **Codex** | Yes: pick the folder as a project | Free plan includes Codex; usage limits are low and shared with other ChatGPT agent features |
| **B · Claude desktop** | Claude desktop app | With a paid plan (Cowork). Free plan: paste `project-pack.md` instead | Free / Pro |
| **C · Gemini desktop** | Gemini app for Mac or Windows | Connected local folders in **Task** mode, **but not offered in Switzerland, the EEA or the UK** (as of Dec 2026). There: paste `project-pack.md` | Free |
| **D · Local model** (optional) | LM Studio or Ollama, plus Codex CLI | Yes, via `codex --oss` (needs a terminal) or an LM Studio filesystem plugin | Free; needs a capable laptop |

TODO: confirm Track A end to end on a free account; check what the free limit allows in one session.

## 3 · Put your material in `sources/` (10 min)

- Next to `00_use-case.md`, copy 2–4 documents into `sources/` as `.md` or `.txt`, numbered: `01_plan.md`, `02_notes.md`.
- Extract text as it is. Don't let an AI summarise the documents first, or your citations will point to the summary instead of your document.
- Give each file a letter for citing, e.g. P = plan, N = notes.
- Why plain text: the assistant cites `file:line`, and you need to be able to check those lines.

**Check:** could each file be pasted into a public chat without worry? If not, remove it.

## 4 · Fill in `AGENTS.md` (10 min)

Replace the two brackets: your project's name, and who you are and how you like answers.

| Track | How the assistant gets these instructions |
| --- | --- |
| A · Codex | Automatically: Codex reads `AGENTS.md` in the project folder |
| B · Claude | Cowork: give it the folder and start with "Read AGENTS.md first". Free plan: paste `project-pack.md` |
| C · Gemini | Task mode with the folder connected: "Read AGENTS.md first". Otherwise paste `project-pack.md` |
| D · Local | `codex --oss` reads `AGENTS.md` like Track A |

## 5 · Draft the project description (20 min)

1. **Open your folder in the tool.** Track A: in Codex, add the folder as a project.
2. **Paste the prompt** "Draft the project description" from `routines.md`.
3. **Read the plan** it shows you, then answer "ok" or correct it.
4. **Let it write** `project-description.md`. Tracks without folder access: copy the answer into the file yourself.
5. **Go through each heading yourself:**
   - Question and purpose: would you say it this way?
   - Current approach: what you actually do now, not what an old plan said.
   - Decisions: only things already decided, with a date. Recommendations go in as "Proposed".
   - Open questions: still questions, not quietly answered. Keep the five that matter most.
   - Spot-check three citations: does the line say what the draft claims?

TODO: screenshots for Track A.

## 6 · Create the dashboard (10 min)

1. Run "Create the dashboard" from `routines.md`.
2. Then run "Trace check". Delete anything that has no source line.

**Check:** owners and dates that no source states are marked UNCLEAR, not guessed.

TODO

## 7 · Your voice (10 min)

Paste three of your own non-sensitive emails into a **separate** chat, ask for a style guide under the headings in `voice.md`, and paste it in.

TODO

## 8 · The weekly routines (40 min)

- **Weekly review:** put new notes in `inbox/`, run "Weekly review" in a new chat, then accept or reject each proposed change.
- **Meeting to actions:** paste one set of meeting notes and run the prompt.
- **Draft reply:** one line on what the email asks, your answer as bullets, then run the prompt.

TODO

## 9 · Stress-test and handoff (20 min)

- **Stress-test:** open a **fresh chat outside the project**, or a different model, and paste `project-description.md` with the "Stress-test" prompt.
- **Handoff:** run "Handoff" and save the result as `HANDOFF.md`.

TODO

## 10 · Test it on a synthetic week (25 min)

The instructor hands out a week of material with 8 planted traps. Run steps 6–8 on it and score the result.

TODO: link the synthetic week and scoring sheet.

---

## Notes from the instructor run-through

<!-- Johanna: add notes here as you go; they become fixes above. Format: date · step · track · what happened · fix -->

| Date | Step | Track | What happened | Fix |
| --- | --- | --- | --- | --- |
| | | | | |

## Sources for the tool facts (checked 25 Dec 2026)

- Codex is included in every ChatGPT plan, including Free: [OpenAI Help](https://help.openai.com/articles/11369540), [Codex quickstart](https://developers.openai.com/codex/quickstart)
- Claude Cowork (folder access) is in paid plans: [claude.com/cowork](https://claude.com/cowork), [Get started with Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)
- Gemini desktop local folders, and that they're not offered in Switzerland, the EEA or the UK on Windows: [Gemini on Mac](https://support.google.com/gemini/answer/17208717), [Windows update, Dec 2026](https://momenticmarketing.com/ai-updates/gemini-windows-folders-2026-12)
- Codex with local models (`--oss`): [Ollama docs](https://docs.ollama.com/codex), [LM Studio docs](https://lmstudio.ai/docs/integrations/codex)
