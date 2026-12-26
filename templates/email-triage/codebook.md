# Codebook: what does this email need from me?

You sort one email at a time into exactly one category. Judge only from the email's text.

## Categories

- **reply_needed**: someone asks me a question or asks for my opinion, and what they need is a written answer.
- **task_or_deadline**: I have to do something other than write back (submit, review, fill in a form, upload, pay, sign), usually by a date.
- **meeting**: the email is about setting up, moving, confirming or cancelling a meeting, call or event that I take part in.
- **fyi**: information that concerns me, but I do not have to do anything.
- **newsletter_or_ad**: mass mailings, promotions, automatic digests and notifications that are not written to me personally.

## Rules for unclear cases

- A meeting invitation that asks me to confirm is **meeting**, not reply_needed.
- If an email asks a question and also sets a task, choose the one that takes more work: usually **task_or_deadline**.
- A reminder about something I must do is **task_or_deadline**, even if it comes from an automatic system.
- If I am only in copy and nobody asks me anything, it is **fyi**.

## Output

- `label`: one of the categories above.
- `evidence_quote`: one sentence or phrase copied word for word from the email that shows why.
- `due_date`: the date by which I must act, as YYYY-MM-DD, or null if the email names none.
