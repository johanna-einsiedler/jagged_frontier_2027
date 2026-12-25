---
title: "Personalized call radar"
---

# Personalized call radar

Every Monday, ChatGPT searches the web for new funding calls, calls for papers, conference deadlines and job ads, scores them against your research profile, and sends you the list.

**You need:** a free ChatGPT account. Nothing to install, no code. Other assistants work too, some only on a paid plan: see the end of the page.

**How it works:** a scheduled task in ChatGPT is a prompt that runs by itself at a time you choose. You write the prompt once: who you are, where to look, and what the list should look like.

<div class="check" markdown="1">

What to know before you start:

1. **Free accounts can have 3 active tasks.** A recurring task can run at most once a day, and on Free you pick a time window (morning, afternoon, night), not an exact time. A weekly digest fits easily.
2. **Web search is uneven.** Some weeks it misses calls, repeats old ones, or gets a deadline wrong. Always check the deadline on the call's own page before you act on it.
3. **It has no reliable memory of what it sent you.** Telling it to skip earlier items helps, but expect some repeats.

</div>

## 1 · Try fundingradar.eu first

[fundingradar.eu](https://fundingradar.eu/about) already covers part of the funding side for free. It refreshes about 25 funding sources daily, including the EU Funding & Tenders Portal, UKRI, SNSF, DFG, NWO, Grants.gov and the Novo Nordisk Foundation. Its email digest ranks calls against keywords you set, and you don't need an account.

<div class="do" markdown="1">

Subscribe to the fundingradar.eu digest, weekly, with your keywords, and confirm the email it sends you.

</div>

It does not cover most foundations outside its list, conferences and calls for papers, or most fellowships and jobs. That is what your ChatGPT digest adds.

## 2 · Write your profile

The profile decides what makes the list. Short and concrete beats complete. The section "Leave out" matters most: it keeps the digest short.

<div class="do" markdown="1">

Copy this block into a note and fill in the brackets:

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

Stuck? Paste the block into a normal ChatGPT chat and ask: "Interview me, one question at a time and at most eight questions, then fill in this profile. Use only what I tell you."

</div>

## 3 · List the sources to check first

Open web search alone is uneven. A fixed list of places you trust makes it much more reliable: the funders, job boards and conference lists you would check yourself.

<div class="do" markdown="1">

Write down 5–10 web addresses, one per line: the calls page of each funder you care about, a job board for your field, a conference list or society page.

</div>

<div class="check" markdown="1">

If ChatGPT suggests sources, open each address before you keep it. A made-up address looks just as real as a correct one.

</div>

## 4 · Test the prompt in a normal chat

Run it once by hand before you schedule it, so you can fix it while you watch.

<div class="do" markdown="1">

1. Open a **new chat** in ChatGPT and paste the prompt below, with your profile and sources filled in.
2. Read the answer. Open three of the links: does the page exist, and does the deadline match?
3. Change the prompt until you are happy with the list. Usually that means a sharper "Leave out".

</div>

```text
Search the web for new funding calls, calls for papers, conference deadlines and job ads that fit my profile below.

Check these sources first:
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

1. Open **Scheduled** in the ChatGPT sidebar and choose **New task**. In the desktop app: the ChatGPT menu at the top left, then **Scheduled**.
2. Paste your tested prompt.
3. Set it to repeat **weekly on Monday**, in the **morning**.
4. Under **Settings → Notifications**, choose how the digest reaches you: **Email**, **Push**, or both.

</div>

You can also type into any chat: "Run this every Monday morning", followed by the prompt.

## 6 · After four weeks: tune it

<div class="do" markdown="1">

1. Look back at the four digests. What did you act on? What was noise? What did you hear about elsewhere that it missed?
2. Sharpen "Leave out" in the profile, and add the sources of anything it missed.
3. Compare with the fundingradar.eu emails: would they alone have covered your funding side?

</div>

To edit the task: open **Scheduled**, then the task, then edit the prompt or the schedule.

## Other assistants

The same prompt works in other assistants with scheduled tasks. Steps 1–4 and 6 stay the same; only step 5 is different.

| Assistant | Plan | Where to schedule it |
| --- | --- | --- |
| **ChatGPT** | Free (3 active tasks) | **Scheduled** in the sidebar → **New task** |
| **Gemini** | Google's help page describes scheduled actions with and without a Google AI plan; up to 10 active | Ask in a chat on gemini.google.com ("every Monday morning, …"), or **Settings and help → Scheduled actions** |
| **Claude** | Paid plans (Pro and up) | **Scheduled** in the sidebar → **New task** |
| **Perplexity** | Pro and up | Your profile → **Tasks** → **+** → **Scheduled** |

---

## Sources

- Scheduled tasks in ChatGPT: limits for Free (3 active tasks, at most once a day, time windows), notifications and the Scheduled page: [OpenAI Help](https://help.openai.com/en/articles/10291617)
- Gemini scheduled actions: [Google Gemini Help](https://support.google.com/gemini/answer/16316416)
- Claude scheduled tasks, on paid plans: [Claude Help Center](https://support.claude.com/en/articles/13854387)
- Perplexity Tasks, on Pro and higher plans: Perplexity's Tasks page in your profile (no public help page found)
- fundingradar.eu sources and digest: [about page](https://fundingradar.eu/about)

Checked 25 Dec 2026. Plans and limits change often.
