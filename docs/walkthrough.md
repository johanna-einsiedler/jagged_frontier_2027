---
title: "Build your own project management assistant"
---

# Build your own project management assistant

Build a personalized project management system for an ongoing project of yours, based on AI.

**You need:** a laptop, one of the desktop apps (ChatGPT or Claude) with at least a free account, and 2–4 short documents about a project of yours (a proposal or summary, some notes). Only use public, synthetic or your own non-sensitive material.

## 1 · Download the template (5 min)

<div class="do" markdown="1">

**Download the template** ([project-management.zip](downloads/project-management.zip)) and unzip it. Rename the folder once you have picked your project in step 2, e.g. `thesis-ch3`.

</div>

## 2 · Think of a use case (10 min)

The setup mainly pays off for a project that goes on for a longer period of time and keeps changing.

**A good use case**

- **runs for weeks or months**
- **has moving parts:** other people are involved, deadlines, decisions, incoming messages;
- **already has some writing:** a plan, notes, an email you sent, enough for 2–4 short documents -> something you can start from
- **can be shared with an AI tool:** your own non-sensitive material, or something you can anonymise or make synthetic;
- **fits on one page** when you describe it.

Some typical examples: a thesis chapter, a research project with co-authors, a grant application, a course you teach or assist, a workshop you organise.

## 3 · Answer the guiding questions (10 min)

<div class="do" markdown="1">

Open `sources/00_use_case.md` in the template folder and write a few lines under each question. Rough notes are fine: the file becomes your first source. The questions in it:

1. Which project is it? What currently lives in your head, your inbox and scattered notes about it?
2. Who else is involved, and how do updates reach you (meetings, email, chat)?
3. What is the next deadline, and what has to happen before it?
4. If a dashboard of this project existed, what would you want to see on it every Monday?

</div>

## 4 · Setup (10 min)

<div class="do" markdown="1">

1. **Install one desktop app** (see the table) and sign in.
2. **Privacy:** check your tool's data controls and decide whether your chats may be used for training.

</div>

| Track | Install | Folder access | Cost |
| --- | --- | --- | --- |
| **A · ChatGPT / Codex** | ChatGPT desktop app (macOS, Windows), switch to **Codex** | Yes: pick the folder as a project | Free plan includes Codex; usage limits are low and shared with other ChatGPT agent features |
| **B · Claude desktop** | Claude desktop app | With a paid plan (Cowork). Free plan: paste `project-pack.md` instead | Free / Pro |

## 5 · Put your material in `sources/` (10 min)

<div class="do" markdown="1">

- Next to `00_use_case.md`, copy 2–4 documents into `sources/`.
- Only Word or PDF files? Put them in `sources/` anyway and run "Convert sources" from `routines.md`: the assistant turns them into text files, unchanged.

</div>

For example, this could be some relevant papers related to your research, an example of an old grant application you wrote, or the syllabus from last year's course.

<div class="check" markdown="1">

Would you paste each document into an AI tool? If not, leave it out or replace the parts you wouldn't share. Make sure nothing in `sources/` contains sensitive information or anything you should not share publicly.

</div>

## 6 · Fill in `AGENTS.md` (10 min)

<div class="do" markdown="1">

Replace the two brackets: your project's name, and who you are and how you like answers.

</div>

| Track | How the assistant gets these instructions |
| --- | --- |
| A · Codex | Automatically: Codex reads `AGENTS.md` in the project folder |
| B · Claude | Cowork: give it the folder and start with "Read AGENTS.md first". Free plan: paste `project-pack.md` |

## 7 · Draft the project description (20 min)

<div class="do" markdown="1">

1. **Open your folder in the tool.** Track A: in Codex, add the folder as a project.
2. **Paste the prompt:** open `routines.md` and paste the prompt under "Draft the project description" into the chat.
3. **Read the plan** it shows you, then answer "ok" or correct it.
4. **Let it write** `project-description.md`. On Claude's free plan there is no folder access: copy the answer into the file yourself.
5. **Go through each heading yourself:**
    - Question and purpose: would you say it this way?
    - Current approach: what you actually do now, not what an old plan said.
    - Decisions: only things already decided, with a date. Recommendations go in as "Proposed".
    - Open questions: still questions, not quietly answered. Keep the five that matter most.
    - Spot-check three citations: does the line say what the draft claims?

</div>

## 8 · Create the dashboard (10 min)

<div class="do" markdown="1">

Run "Create the dashboard" from `routines.md`. It fills in `dashboard.html`: open that file in your browser.

Take a look at the dashboard: Are you happy with this? Answer a few questions

</div>

## 9 · Regular routines (40 min)

Each routine is a prompt in `routines.md`. Start a new chat for each one: the folder carries the context, not the chat.

| Routine | When | What you do |
| --- | --- | --- |
| Weekly review | Every week, e.g. Monday morning (every two weeks for a slower project) | Put the new notes in `inbox/`, run "Weekly review", then accept or reject each proposed change to the project description |
| Meeting to actions | After each meeting | Paste the meeting notes and run the prompt; check every owner and date |
| Draft reply | When an email needs an answer | One line on what the email asks, your answer as bullets, then run the prompt |
| Stress-test | Monthly, and before a big decision | In a fresh chat outside the project (step 10) |
| Handoff | At the end of every working session | Run "Handoff" and save the result as `HANDOFF.md` (step 10) |
| Convert sources | Whenever you add Word or PDF files | Run "Convert sources" (step 5) |

<div class="do" markdown="1">

**Today:** run the weekly review once, and one other routine that fits your project.

</div>

## 10 · Stress-test and handoff (20 min)

<div class="do" markdown="1">

- **Stress-test:** open a **fresh chat outside the project**, or a different model, and paste `project-description.md` with the "Stress-test" prompt.
- **Handoff:** run "Handoff" and save the result as `HANDOFF.md`.

</div>

## 11 · Test it on a week of your own (25 min)

<div class="do" markdown="1">

Write a short note of what next week could bring for your project (a meeting note, an email you might get, a changed plan) and plant three or four traps in it, for example:

- a date written as 03/04 (March 4 or April 3?)
- a task with no owner
- a decision that contradicts your project description
- something that is already done

Put it in `inbox/`, run the weekly review (step 9), and check: did the assistant flag each trap, or quietly guess? If you'd rather not know the traps, swap notes with your neighbour.

</div>

---

## Sources

**The approach.** The folder, the dashboard, the weekly review, the stress test and the handoff are adapted from Chris Blattman's workflows:

- [Project management](https://claudeblattman.com/workflows/project-management/): project folder, living dashboard, weekly review
- [Weekly review: the mechanics](https://claudeblattman.com/workflows/weekly-review/)
- [Stress-Test Any Plan](https://claudeblattman.com/hyperlinks/plan-review-browser): the fresh-chat review with a PROCEED / REVISE FIRST verdict
- [Starter kit for newcomers](https://claudeblattman.com/starter-kit/newcomers), step 7 "Save where you landed": the handoff

**The tools** (checked 25 Dec 2026; plans change often):

- Codex is included in every ChatGPT plan, including Free: [OpenAI Help](https://help.openai.com/articles/11369540), [Codex quickstart](https://developers.openai.com/codex/quickstart)
- Claude Cowork (folder access) is in paid plans: [claude.com/cowork](https://claude.com/cowork), [Get started with Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork)
