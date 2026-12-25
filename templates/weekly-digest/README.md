# Weekly digest

Every Monday, GitHub collects new items from `sources.yml`, Codex scores them against `profile.md`, and the result is emailed to you and saved in `digests/`.

| File | What it is |
| --- | --- |
| `profile.md` | Who you are and what you are looking for. **Fill this in.** |
| `sources.yml` | Feeds to read, and the mailbox folder with your newsletters. **Fill this in.** |
| `prompt.md` | The instructions Codex gets. Change them if the digest is not what you want. |
| `digest.py` | Collects the items and sends the email. No need to touch it. |
| `.github/workflows/weekly-digest.yml` | The weekly schedule. |
| `digests/` | One file per week, written by the job. |
| `seen.json` | What the job has already read, so nothing comes twice. |

Step-by-step instructions: the "Weekly digest" page on the course site.

Never commit `auth.json` or your Gmail app password. They go into GitHub secrets only.
