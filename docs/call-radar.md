---
title: "Personalized call radar"
---

# Personalized call radar

Once a week, have an AI search the web for new funding calls, calls for papers, conference deadlines and job ads that match your profile and send you the list.

**You need:** a free personal Google account, for Gemini. Other AI assistants work too, most of them only on a paid plan. This tutorial uses the free Gemini version, the setup is very similar: see [Other assistants](#other-assistants) at the end of this page.

**How it works:** You write a prompt that contains information about who you are, where the AI should look, and what the weekly digest should look like. The task then runs every week.

## 1 · Write your profile

The profile decides what makes the list. Short and concrete beats complete. The section "Leave out" matters most: it keeps the digest short.

<div class="do" markdown="1">

Copy this block into a note. Fill in the brackets yourself, or let Gemini do it in step 2:

```text
MY PROFILE
Career stage: [e.g. postdoc, 3 years after PhD]
Field and methods: [e.g. computational social science; text as data, causal inference]
Based in, and could move to: [e.g. Basel; open to Denmark, Germany]
Citizenship or residence, if calls depend on it: [optional]
Funding I want: [e.g. own-salary grants, small project grants, travel grants]
Conferences and calls for papers: [topics; how far I would travel]
Jobs and fellowships: [e.g. assistant professor, tenure track, in Europe]
Leave out: [e.g. calls for PhD students only, clinical trials, anything needing a permanent position]
```

</div>

## 2 · Let Gemini fill it in from your work

Gemini writes a sharper profile when it can see what you have done: your publications, and calls you applied to before.

<div class="do" markdown="1">

1. Open a **new chat** on gemini.google.com and paste the prompt below, with your profile block and your Google Scholar link.
2. Attach a few files: your CV, two or three of your papers, and the texts of calls you applied to before.
3. Answer its questions, then read the profile it gives you. Correct anything that is off, and keep it to one screen.

```text
Fill in the profile below for me. Use my Google Scholar page and the files I attach: my CV, my papers, and calls I applied to before. Use only what is in them or what I tell you, and do not guess.
Ask me, one question at a time, about anything you cannot tell from them, especially what to leave out.
Then show me the finished profile.

My Google Scholar page: [link]

[paste the profile block from step 1]
```

</div>

<div class="check" markdown="1">

Only attach what you would be fine sharing with Gemini. Published papers and public call texts are fine; unpublished applications, reviews and anything with other people's data are not. Free accounts can only upload a few files.

</div>

## 3 · List the sources to check first

Open web search alone is uneven. A fixed list of places you trust makes it much more reliable: the funders, job boards and conference lists you would check yourself.

<div class="do" markdown="1">

[fundingradar.eu](https://fundingradar.eu/about) is already in the prompt: it collects open calls from about 25 funders, including the EU Funding & Tenders Portal, UKRI, SNSF, DFG, NWO, Grants.gov and the Novo Nordisk Foundation. Add 5–10 more web addresses, one per line: the calls page of each funder it does not cover, a job board for your field, a conference list or society page.

</div>

<div class="check" markdown="1">

If Gemini suggests sources, open each address before you keep it. A made-up address looks just as real as a correct one.

</div>

## 4 · Test the prompt in a normal chat

Run it once by hand before you schedule it, so you can fix it while you watch.

<div class="do" markdown="1">

1. Open a **new chat** on gemini.google.com and paste the prompt below, with your profile and sources filled in.
2. Read the answer. Open three of the links: does the page exist, and does the deadline match?
3. Change the prompt until you are happy with the list. Usually that means a sharper "Leave out".

</div>

```text
Search the web for new funding calls, calls for papers, conference deadlines and job ads that fit my profile below.

Check these sources first:
https://fundingradar.eu (search it for the topics in my profile)
[your 5–10 addresses, one per line]
Then search more widely.

Rules:
- Only include items you found on a web page, and link to that page.
- Give the deadline exactly as the page states it. If there is none, or it is ambiguous (like 03/04), write UNCLEAR.
- Leave out anything that closes in less than 10 days, and anything under "Leave out" in my profile.
- Leave out anything you already listed in an earlier run of this task.

Return a table with the columns: Fit (High / Mid / Low), What, Type (funding / call for papers / conference / job), Deadline, Link.
Under the table, one line per High item on why it fits my profile.
End with one line: how many items you left out, and why.

[paste your profile here]
```

## 5 · Schedule it every Monday

<div class="do" markdown="1">

1. In the **same Gemini chat** where the test worked, write: "Run this every Monday morning."
2. Gemini replies with a summary of the schedule. Check the day, the time, and that it runs the whole prompt.
3. To find or change it later: **Scheduled** in the Gemini sidebar, or **Settings and help → Scheduled actions**.

</div>

<div class="check" markdown="1">

- The digest arrives as a notification on your phone and as an unread chat on gemini.google.com, not by email.
- History (Gemini Apps Activity) must be on, or schedules don't work.
- Open the results now and then: Gemini can turn a schedule off after a while of inactivity. You can turn it back on.
- No schedule option yet? Google is rolling it out to personal accounts gradually.

</div>

**Fallback, always works:** keep the tested prompt in a note, set a calendar reminder for Monday morning, and paste it into a new chat yourself. Two minutes a week.

## 6 · After four weeks: tune it

<div class="do" markdown="1">

1. Look back at the four digests. What did you act on? What was noise? What did you hear about elsewhere that it missed?
2. Sharpen "Leave out" in the profile, and add the sources of anything it missed.

</div>

To edit the task: open **Scheduled**, then the task, then edit the prompt or the schedule.

## Other assistants

The same prompt works in other assistants with scheduled tasks. Steps 1–4 and 6 stay the same; only step 5 is different.

| Assistant | Plan | How to schedule it |
| --- | --- | --- |
| **Gemini** | Free with a personal Google account, up to 10 active | In the chat: "Run this every Monday morning" |
| **ChatGPT** | Free, 3 active tasks. In our test the scheduled run could not search the web | **Scheduled** in the sidebar → **New task** |
| **Claude** | Paid plans (Pro and up) | **Scheduled** in the sidebar → **New task** |
| **Perplexity** | Pro and up | Your profile → **Tasks** → **+** → **Scheduled** |

---

## Sources

- Scheduled tasks in ChatGPT: limits for Free (3 active tasks, at most once a day, time windows), notifications and the Scheduled page: [OpenAI Help](https://help.openai.com/en/articles/10291617)
- Gemini scheduled actions, who can use them, limits and delivery: [Google Gemini Help](https://support.google.com/gemini/answer/16316416)
- Claude scheduled tasks, on paid plans: [Claude Help Center](https://support.claude.com/en/articles/13854387)
- Perplexity Tasks, on Pro and higher plans: Perplexity's Tasks page in your profile (no public help page found)
- fundingradar.eu sources and digest: [about page](https://fundingradar.eu/about)

Checked 25 Dec 2026. Plans and limits may change.
