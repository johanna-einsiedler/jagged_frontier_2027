---
title: "Work on your Overleaf paper with a coding agent"
---

# Work on your Overleaf paper with a coding agent

Let an agent edit your Overleaf project. The agent works on a copy of your project in a folder on your laptop and Git transfers the changes to Overleaf and back. Your co-authors can keep working in Overleaf as before.

**You need:** an Overleaf project with Git integration (a paid feature: it works when the project’s owner has a paid plan - the University of Basel provides one), Git on your laptop, and one coding agent: Codex in the ChatGPT desktop app (the free plan is enough for small tasks) or Claude Code (paid Claude plans only).

**What to know before you start:**

**The agent reads the whole project folder:** text, bibliography, figures and any data files in it. Use a paper you may share with an AI tool, and ask your co-authors first if it is a joint paper.

## 1 · Get the project’s Git link

<div class="do" markdown="1">

1. Open your project in Overleaf.
2. In the menu on the left, choose **Integrations**, then **Git**.
3. A window shows a command of this form. Copy it. The number at the end is your project’s ID.

   ```bash
   git clone https://git.overleaf.com/1234567
   ```

</div>

## 2 · Create a token

Overleaf does not accept your normal password here. It uses a **Git authentication token**: a long password made only for this purpose.

<div class="do" markdown="1">

1. In the same window, click **Generate token**. Later you find your tokens in Overleaf under **Account settings**.
2. Copy the token and save it in your password manager **now**. Overleaf does not show it in full again.

One token works for all your projects. It is valid for one year; then you have to make a new one.

</div>

## 3 · Copy the project to your laptop

<div class="do" markdown="1">

1. Open a terminal. Mac: the app **Terminal**. Windows: **Git Bash**, which comes with [Git for Windows](https://git-scm.com/downloads/win).
2. Check that Git is installed. On a Mac, the first time this offers to install Apple’s developer tools: accept.

   ```bash
   git --version
   ```

3. Only the first time you use Git on this computer: tell it who you are (the name appears in the project’s history), how to combine your changes with a co-author’s, and to keep the token in your computer’s own password store.

   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "you@example.org"
   git config --global pull.rebase false
   git config --global credential.helper osxkeychain   # Mac only; Git for Windows does this by itself
   ```

4. Go to the folder where you keep your papers and run the command from step 1, with a folder name at the end:

   ```bash
   cd ~/Documents
   git clone https://git.overleaf.com/1234567 my-paper
   ```

5. When it asks: **Username** is the word `git`. **Password** is your token.

</div>

## 4 · Open the folder with the agent

Open **only** `my-paper/`, not the folder above it.

<div class="do" markdown="1">

- **Codex:** in the ChatGPT desktop app, switch to **Codex** and add `my-paper/` as a project. Keep the default permissions (“workspace”). Don’t choose full access.
- **Claude Code:** in the Claude desktop app, open the **Code** tab, choose **Local** and pick `my-paper/` as the folder. Keep the permission mode **Manual**, in which Claude asks before it edits a file or runs a command.
- **In a terminal instead:** go into the folder with `cd ~/Documents/my-paper`, then type `codex` or `claude`.

</div>

<div class="check" markdown="1">

- Ask: “Which files are in this project, and which one is the main file? Change nothing.” The answer should name your files.
- With these settings the agent asks you before it runs a command that reaches Overleaf, such as `git push`. That is what you want: nothing goes to Overleaf without your yes (step 6).

</div>

## 5 · Give the agent its rules

Both agents read an instruction file in the project folder at the start of every chat.

<div class="do" markdown="1">

1. In `my-paper/`, create a text file called `AGENTS.md` and paste the rules below. Change them to fit your paper.
2. Claude Code reads `CLAUDE.md` instead. Create it with one line in it: `@AGENTS.md`. Then both agents follow the same rules.
3. Keep both files on your laptop only. Otherwise your next push puts them into the Overleaf project, where your co-authors see them. In the terminal, inside `my-paper/`:

   ```bash
   printf 'AGENTS.md\nCLAUDE.md\n' >> .git/info/exclude
   ```

The rules to paste into `AGENTS.md`:

```text
# Paper: [working title]. Authors: [names]. I am [name], [field].

## How to work with me
- Before you change anything, tell me in plain language what you plan to change, and in which file.
- Change only what I ask for. Leave every other sentence, label and reference as it is.
- One small change at a time. Then stop, so that I can read what changed.

## Text
- Keep my wording and my voice. Do not improve sentences I did not name.
- Never add a claim, a number or a result that is not already in the paper, unless I gave it to you.

## References
- Never invent a reference. Add an entry to the bibliography file only if I gave you its DOI or the full entry.
- If a citation key has no entry in the bibliography file, list it. Do not fill it in.

## LaTeX
- Do not rename or move files or folders.
- Do not change the document class, the packages or the journal template.

## Git
- At the start of a session, run git pull.
- Commit and push only when I tell you to. Show me what changed first.
- Never ask me for a password or a token. If Git asks for one, stop and tell me.
```

**A good idea: a notes folder.** Create a folder `notes/` in `my-paper/` and add the rule below. The agent then reads the paper but writes only into `notes/`: its suggestions, lists and drafts land there, and you copy what you want into the paper yourself.

```text
## Where you may write
- Write only inside the folder notes/. Never change any other file.
```

To keep the folder on your laptop only, add `notes/` to the same list as the two rule files: `printf 'notes/\n' >> .git/info/exclude`

</div>

<div class="check" markdown="1">

- `git status` does not list `AGENTS.md` or `CLAUDE.md`.
- The rules are requests, not locks. What protects the paper is that the agent asks before it pushes: look at the changes first (step 6).

</div>

## 6 · Let the agent pull and push

You don’t have to type Git commands yourself. Say in plain words what you want: the agent runs the commands, and asks for your permission before it pulls or pushes.

<div class="do" markdown="1">

1. **Start a session:** “Pull the latest version from Overleaf.”
2. **Ask** for one small change. Step 7 has examples.
3. **Look at it:** “Show me exactly what you changed.”
4. **Send it:** “Commit this and push it to Overleaf.” If you don’t want the change: “Undo your changes.”

</div>

<div class="check" markdown="1">

- You don’t paste the token for this. Your computer stored it in step 3, and Git uses it by itself when the agent pushes. If the agent ever asks you for a password or a token, don’t type it into the chat: run `git pull` once in the terminal yourself and enter it there.
- When the agent asks whether it may run a command, allow that one command. Don’t switch to full access.
- After the push the change is in Overleaf. Recompile there and look at the PDF: the agent has not seen the compiled paper.
- The push is refused: a co-author edited in the meantime. Say “Pull, then push again.”

</div>

## 7 · Three tasks to start with

Start with tasks whose result you can check quickly. After each one, look at the change and send it as in step 6.

| Task | What to type | Why this one |
| --- | --- | --- |
| **Look, don’t touch** | “Read the project and tell me which file holds which section. Change nothing.” | Shows what the agent sees |
| **A check** | “List every citation key that has no entry in the bibliography file, and every entry that is never cited. Change nothing.” | Tedious for you, easy to verify |
| **A small edit** | “Shorten the abstract to 150 words. Keep every number and every claim. Then stop and tell me what you changed.” | One paragraph, easy to check |

## When something goes wrong

| What you see | What it means | What to do |
| --- | --- | --- |
| `Authentication failed` | The token is wrong, was deleted, or is more than a year old | Make a new token (step 2). On a Mac, delete the old entry for `git.overleaf.com` in the app **Keychain Access**. Then run `git pull` in the terminal yourself, inside `my-paper/`, and enter the new token there |
| The agent asks you for a password or a token | The token is not stored on this computer | Don’t type it into the chat. Run `git pull` in the terminal yourself, inside `my-paper/`, and enter the token there |
| The push is `rejected` | Someone changed the project in Overleaf since your last pull | Tell the agent: “Pull, then push again.” |
| `CONFLICT` after a pull | You and a co-author changed the same lines, or lines right next to each other. In LaTeX a whole paragraph is often one line | Ask the agent to show you both versions, and say which one to keep. To give up and go back: “Abort the merge.” |
| The push fails after something was renamed or moved | Overleaf handles renamed files and folders badly | Ask the agent to undo the rename, and rename in Overleaf instead |
| The agent says it cannot reach the internet | It has not been allowed to run this command with internet access | Allow the command when it asks for permission |

**Limits of Overleaf’s Git link:** one line of history only (no branches, no tags), no storage for very large files, and a renamed file counts as a deleted file plus a new one.

## Other routes

- **Overleaf’s own connector (Overleaf MCP)** lets Claude or ChatGPT edit the project directly, without a copy on your laptop. It is part of Overleaf’s paid individual plans and does not work with Gemini in the browser. See Overleaf’s page under Sources.

## Sources

**Tool facts** (checked 27 Dec 2026; plans and menus change often):

- Overleaf: [Git integration](https://docs.overleaf.com/integrations-and-add-ons/git-integration-and-github-synchronization/git-integration), [Git authentication tokens](https://docs.overleaf.com/integrations-and-add-ons/git-integration-and-github-synchronization/git-integration/git-integration-authentication-tokens), [Overleaf MCP](https://docs.overleaf.com/integrations-and-add-ons/overleaf-mcp)
- Claude Code: [Quickstart](https://code.claude.com/docs/en/quickstart), [Desktop app](https://code.claude.com/docs/en/desktop)
- Codex: [Approvals and security](https://developers.openai.com/codex/agent-approvals-security), [Codex in ChatGPT plans](https://help.openai.com/articles/11369540)
- Git: [Storing credentials](https://git-scm.com/docs/gitcredentials)
