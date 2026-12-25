---
title: "A weekly digest of calls and jobs"
---

# A weekly digest of calls and jobs

Every Monday, a small job on GitHub collects new funding calls, calls for papers, conference deadlines and job ads from sources you choose. Codex scores them against your research profile, and the matches land in your inbox.

**You need:** a free GitHub account, a free ChatGPT account (for Codex) and a free Gmail address just for this. A laptop with a terminal for one step (step 6).

**How it works:** `sources.yml` says where to look: feeds, plus newsletters that arrive in the Gmail address. `profile.md` says what you are looking for. Once a week the job reads everything new, makes **one** Codex call to score it, emails you the result and saves a copy in the repo.

<div class="check" markdown="1">

Three things to know before you build it:

1. **Free Codex is a trial allowance.** OpenAI lists the Free plan as "limited trial access to Codex" and publishes no numbers. That is why the job makes one call a week. OpenAI can shrink or remove the allowance. If a call fails, you still get the unscored list.
2. **Signing in to Codex from GitHub is fragile.** OpenAI recommends API keys for automation and calls account login a path for trusted, private automation only. So the repo must be private, and the login can expire. Then you redo step 6, which takes two minutes.
3. **Most foundations have no feed.** Only a minority of sources can be read automatically. The rest come in as newsletters to the Gmail address.

</div>

## 1 · Try fundingradar.eu first

[fundingradar.eu](https://fundingradar.eu/about) already does part of the job for free. It refreshes about 25 funding sources daily, including the EU Funding & Tenders Portal, UKRI, SNSF, DFG, NWO, Grants.gov and the Novo Nordisk Foundation. Its email digest ranks calls against keywords you set, and you don't need an account.

<div class="do" markdown="1">

Subscribe to the fundingradar.eu digest, weekly, with your keywords. Confirm the email it sends you. In step 2 you will switch the address to your new Gmail.

</div>

What it does not cover: most foundations outside its list, conferences and calls for papers, and most fellowships and jobs. That is what your own digest adds. After four weeks, check whether fundingradar alone would have been enough for the funding side.

## 2 · Make a Gmail address for the digest

The job reads newsletters from this address and sends the digest from it. Keep it separate from your work email.

<div class="do" markdown="1">

1. Create a new Gmail address, for example `yourname.digest@gmail.com`.
2. Turn on **2-Step Verification** in its Google account settings (Security). Google only offers app passwords once that is on.
3. Create an **app password**: search for "App passwords" in the Google account settings. Keep it for step 7. It is a 16-letter password the job uses instead of your real one.
4. Subscribe this address to the newsletters you want read: the fundingradar.eu digest, funder newsletters, mailing lists in your field.

</div>

## 3 · Download the digest template

<div class="do" markdown="1">

Download [weekly-digest.zip](downloads/weekly-digest.zip) and unzip it.

</div>

| File | What it is |
| --- | --- |
| `profile.md` | Who you are and what you are looking for. You fill this in. |
| `sources.yml` | The feeds to read, and the mailbox settings. You fill this in. |
| `prompt.md` | The instructions Codex gets. |
| `digest.py` | Collects the items and sends the email. |
| `.github/workflows/weekly-digest.yml` | The weekly schedule. |

The `.github` folder is hidden on a Mac: press Cmd+Shift+. in Finder to see it.

## 4 · Personalise your profile and sources

This is where the digest becomes yours. Use the assistant from the main walkthrough for both.

<div class="do" markdown="1">

1. Open the unzipped folder in Codex (or Claude) and paste:
   > Interview me, one question at a time and at most eight questions, then fill in profile.md. Use only what I tell you. Show me the file before you save it.
2. Read `profile.md` yourself. The section "What to leave out" matters most: it keeps the digest short.
3. Add feeds to `sources.yml`: look for "RSS", "feed" or the feed icon on the calls, news or jobs pages you check today. Paste the feed address, not the page address.

</div>

<div class="check" markdown="1">

If the assistant suggests feed addresses, open each one in your browser before you keep it. A made-up address looks just as real as a correct one.

</div>

## 5 · Put it in a private GitHub repository

<div class="do" markdown="1">

1. On GitHub, create a **new repository**, for example `weekly-digest`, and set it to **Private**.
2. Upload all files from the folder, including the hidden `.github` folder. (Dragging the whole folder onto the upload page works. Or use GitHub Desktop.)
3. Check that the repository shows `.github/workflows/weekly-digest.yml`. Without it, nothing runs.

</div>

## 6 · Sign in to Codex once, on your laptop

The job uses your free ChatGPT login. You create it once on your laptop and hand a copy to GitHub. Use a separate folder for this login, so the Codex app on your laptop never uses (and changes) the same copy.

<div class="do" markdown="1">

In a terminal:

```bash
npm install -g @openai/codex          # needs Node.js; or: brew install codex
export CODEX_HOME="$HOME/codex-digest-login"
mkdir -p "$CODEX_HOME"
echo 'cli_auth_credentials_store = "file"' > "$CODEX_HOME/config.toml"
codex login                           # sign in with your free ChatGPT account
```

Check that the login can renew itself:

```bash
python3 -c "import json,os
a = json.load(open(os.path.expanduser('~/codex-digest-login/auth.json')))
print(a.get('auth_mode'), bool((a.get('tokens') or {}).get('refresh_token')))"
```

This should print `chatgpt True`.

</div>

<div class="check" markdown="1">

`auth.json` works like a password. Never commit it, paste it into a chat, or share it. It goes into a GitHub secret only (step 7), and after that you can delete the `codex-digest-login` folder.

</div>

## 7 · Add the secrets on GitHub

The job finds your logins in the repository's secrets: **Settings → Secrets and variables → Actions → New repository secret**.

<div class="do" markdown="1">

| Secret | Value |
| --- | --- |
| `CODEX_AUTH_JSON` | The whole content of `~/codex-digest-login/auth.json`. On a Mac: `pbcopy < ~/codex-digest-login/auth.json`, then paste. |
| `GMAIL_ADDRESS` | Your digest Gmail address |
| `GMAIL_APP_PASSWORD` | The app password from step 2 |
| `DIGEST_TO` | Where the digest should go, e.g. your work email (optional: without it, it goes to the Gmail address) |
| `GH_PAT` | A token that lets the job save the renewed Codex login (see below) |

</div>

**Why `GH_PAT`:** when the login is about eight days old, Codex renews it and writes the new version into `auth.json`. GitHub throws the machine away after each run, so the job has to save the renewed file back into the `CODEX_AUTH_JSON` secret, and that needs a token.

<div class="do" markdown="1">

Create it under your GitHub profile: **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token**.

- Repository access: **Only select repositories** → your digest repository
- Permissions: **Secrets: Read and write**. Nothing else.
- Expiration: up to a year. Put a reminder in your calendar.

</div>

## 8 · Run it once by hand

<div class="do" markdown="1">

1. In the repository, open **Actions → Weekly digest → Run workflow**.
2. Wait two to three minutes, then check your inbox.
3. Open `digests/` in the repository: the same digest is saved there.

</div>

<div class="check" markdown="1">

- **Subject ends in "(unscored)":** Codex did not answer. Open the run in the Actions tab, step "Score with Codex". A `401` means: redo steps 6 and 7. A limit message means: the free allowance is used up for now.
- **No email at all:** check `GMAIL_ADDRESS` and `GMAIL_APP_PASSWORD`.
- **"Feed could not be read":** the address in `sources.yml` is a page, not a feed.

</div>

From now on it runs every Monday morning by itself.

## 9 · After four weeks: tune it

<div class="do" markdown="1">

1. Read the four digests in `digests/`. What did you act on? What was noise?
2. Change `profile.md`, especially "What to leave out", and remove feeds that only add noise.
3. Compare with the fundingradar.eu emails: would they alone have covered your funding side?

</div>

---

## Sources

- Codex Free plan, "limited trial access to Codex", no usage numbers: [Codex pricing](https://chatgpt.com/codex/pricing/?type=individual), [OpenAI Help](https://help.openai.com/en/articles/11369540)
- Using a ChatGPT login in CI, `auth.json`, renewal and write-back: [Codex CI/CD auth guide](https://learn.chatgpt.com/docs/auth/ci-cd-auth)
- `codex exec`, sandbox and output file: [Codex non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- fundingradar.eu sources, digest and dataset: [about page](https://fundingradar.eu/about), [dataset snapshot on Zenodo](https://doi.org/10.5281/zenodo.23169743)

Checked 25 Dec 2026. Plans and limits change often.
