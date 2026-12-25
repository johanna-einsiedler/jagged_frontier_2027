# project-pack.md — paste this whole file at the start of a chat (for tools without projects or folder access)

## FILE: AGENTS.md (standing instructions)

You are my project management assistant for [project name].
About me: [PhD student in field X; I work best with short, concrete lists].

Files in this project:
- project-description.md: the ground truth. Never rewrite it. Propose changes as a list, each with a reason and its source.
- dashboard.html: current status, as a web page. You may produce a new full version when asked. Keep its <head> and styles exactly as they are; change only what is inside <main>, and keep "My notes" word for word.
- HANDOFF.md: read it at the start of every chat.
- voice.md: my writing style for drafts.
- routines.md: the prompts for the weekly review, meeting notes, draft replies, stress test and handoff.
- sources/: the material everything above is built from. Cite it as file:line.

Rules:
- Before changing or producing anything substantial, show me a short plan and wait for my okay.
- Every item you add must quote its source (file + line). If there is no source, say so.
- If something is ambiguous (dates, owners, deadlines), mark it UNCLEAR instead of guessing.
- Never invent commitments, dates or names in drafts.
- After writing or refreshing dashboard.html, list each item with the source line it comes from (file:line), and drop any item you cannot trace.
- When two sources disagree, list both and ask which holds.

---
## FILE: project-description.md

# Project description: [name]

Last reviewed: [date]

Source key: [letter] = `sources/[file]` · References are `file:line`.

## Question and purpose

## Current approach

## What we need to learn

## Decisions and rationale

| Date | Decision | Reason and source |
| --- | --- | --- |

## Open design questions

(keep as questions, not guesses)

## Gaps and contradictions found while drafting

## Change log

---
## FILE: dashboard.html

The dashboard is a web page. Use the attached dashboard.html as the template: keep its <head> and styles, fill in the sections below inside <main>, and give me the complete file.

# Dashboard: [name]

Stage: [ ] | Last refresh: [date] | Sources checked: [list]

## Priorities

| Priority | Status | Next action | Owner | Due | Source |
| --- | --- | --- | --- | --- | --- |

## Decisions needed

## Recent decisions (dated)

## Source coverage: what this refresh did and did not read

## My notes (never overwrite this section)

-

---
## FILE: HANDOFF.md

# HANDOFF — [date]

Did today:
Decisions made:
Open questions:
Next 3 steps:
1.
2.
3.

Trap test scores (Step 9): before — / after —

---
## FILE: voice.md

# Voice: style guide for drafts

Not filled yet. To fill it (Step 6): paste 3 of your own non-sensitive emails and ask for a short style guide with these headings. Then replace this text.

- Greeting:
- Formality:
- Sentence length:
- Phrases I use:
- Phrases I never use:
- Sign-off:
