# Steps: what to fill in for a new project

Work top to bottom. Each step says which file, what to put in, and how to check it. A filled-in example is linked on the course website.

## Step 1 · Sources (10 min)

**File:** `sources/`

1. Add 2–4 starting documents as `.md` or `.txt`: a proposal or 1–2 page summary, your notes, maybe a timeline or an email you wrote. Number them: `01_proposal.md`, `02_notes.md`.
2. Give each one a letter for citing, e.g. P = proposal, N = notes.
3. Remove anything that isn't yours to share: colleagues' emails, participant data, unpublished data.

**Check:** could you paste every file into a public chat without worrying? If not, take it out.

## Step 2 · Standing instructions (10 min)

**File:** `AGENTS.md` (Codex reads it automatically; in other tools paste it into the instructions field, or start with "Read AGENTS.md first")

| Placeholder | What to write |
| --- | --- |
| `[project name]` | The project's short name, e.g. "Thesis – Chapter 3" |
| `[PhD student in field X; ...]` | Your role and field, plus how you like answers: lists or prose, short or detailed, which language |

Optionally add one or two rules of your own, e.g. "Answer in German" or "Never suggest new analyses, only track the planned ones."

**Check:** keep the rule "Never rewrite project-description.md".

## Step 3 · Project description (20 min)

**File:** `project-description.md`

Run "Draft the project description" from `routines.md`, then go through each heading yourself:

| Heading | What goes there | Typical source |
| --- | --- | --- |
| Last reviewed / Source key | Today's date; your letters, e.g. `P = sources/01_proposal.md` | — |
| Question and purpose | The question or goal in one or two sentences, and why it matters | Plan |
| Current approach | Data, method, design: what you are actually doing now | Proposal, notes |
| What we need to learn | What the project has to find out or check before it can succeed | Proposal, your head |
| Decisions and rationale | Only things already decided, each with a date and a source. Recommendations go in as "Proposed" | Notes, emails, supervisor meetings |
| Open design questions | Things not yet decided, written as questions | Notes, your head |
| Gaps and contradictions | Where your sources disagree or are silent | What the AI flagged |
| Change log | `[date]: first version` | — |

Expect to write a good part of this yourself; that is the point of the exercise.

**Check:** does every claim have a `file:line` reference? Is anything that is still open written as a decision?

## Step 4 · Dashboard (10 min)

**File:** `dashboard.html`

Run "Create the dashboard".

| Section | What goes there |
| --- | --- |
| Stage / Last refresh / Sources checked | e.g. "data collection", today's date, the letters you used |
| Priorities | 3–8 rows: next action, owner, due date, source. Owner or date not in a source → UNCLEAR |
| Decisions needed | The open questions that block work, each with a source |
| Recent decisions (dated) | Copy from the project description's decisions table |
| Source coverage | What was read, what wasn't, how many items came from each file |
| My notes | Your own notes. The AI never touches this section |

**Check:** run "Trace check" from `routines.md`. Anything without a source line is invented and goes.

## Step 5 · Voice (10 min)

**File:** `voice.md`

Paste 3 of your own non-sensitive emails into a chat, ask for a style guide with the headings in the file (greeting, formality, sentence length, phrases you use, phrases you never use, sign-off), and paste the result in.

**Check:** does it sound like you? Correct anything that doesn't.

## Step 6 · Handoff (5 min)

**File:** `HANDOFF.md`

Run "Handoff" at the end of the session: what you did, decisions, open questions, next 3 steps, under 15 lines.

## Step 7 · Put it in your tool (5 min)

- **Project feature (Claude, ChatGPT):** instructions from Step 2 into the instructions field; upload the core files and `sources/`.
- **No project feature:** rebuild `project-pack.md` (instructions, then the four core files in turn) and paste it at the start of each chat, followed by the sources you need.
- **Codex or another folder agent:** open this folder; it reads `AGENTS.md`.

## Every week after that

1. New material into `inbox/`, named with its date.
2. New chat → "Weekly review".
3. Accept or reject each proposed change to `project-description.md`; replace `dashboard.html`.
4. Move processed files from `inbox/` to `sources/`.
5. End with "Handoff".
