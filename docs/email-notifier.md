---
title: "Email notifier with a local model"
---

# Email notifier with a local model

Get a notification only for the emails that need you. A model on your own computer reads every incoming email and sorts it by rules that you write. No email is moved, hidden or marked, and no email leaves the computer.

This page describes the setup I use myself: Apple Mail on a Mac, the model Gemma 4 12B, and five categories of which three notify me. A version for Windows is at the end. **The Windows version has not been tested.**

**You need:** a Mac with Apple Mail, [Ollama](https://ollama.com), about 9 GB of free disk space and half an hour. The model is a 7.6 GB download and has to fit into the computer’s memory while it runs, so it does not run on a Mac with 8 GB of memory.

**What to know before you start:**

1. **Emails hold other people’s personal data.** The rule of this course is that they do not go into a cloud AI tool. This setup is the one exception, for one reason: the model runs on your own computer and the scripts talk to nothing else. Keep it that way. The folder with the scripts and the log belongs directly in your home folder, not in a folder that a cloud service or an AI assistant can read.
2. **The model makes mistakes.** It only decides whether you get a notification. An email that it judges wrongly stays in your inbox like any other. If the model gives no usable answer, you get a notification.
3. **How far this is tested.** On one Mac, with a handful of test emails. A smaller model (Apertus 8B) mislabelled several of the same emails, which is why this page uses Gemma 4 12B. Check your own log in the first weeks (step 8).
4. **You keep reading your mail where you read it now.** Outlook on the Mac cannot be scripted, so Apple Mail does the listening in the background.

## 1 · Install the model

<div class="do" markdown="1">

1. Install [Ollama](https://ollama.com) and open it.
2. In Terminal, download the model and check that it is there:

   ```bash
   ollama pull gemma4:12b
   ollama list
   ```

   The list should show a line with `gemma4:12b`.

</div>

## 2 · Put the files into a private folder

<div class="do" markdown="1">

1. [Download the files](downloads/email-triage.zip) and unzip them.
2. Copy the folder into your home folder under the name `email-triage-private`. If the unzipped folder is in Downloads:

   ```bash
   cp -R ~/Downloads/email-triage ~/email-triage-private
   cd ~/email-triage-private
   ```

3. Take my rules as your starting point. The notifier reads its rules from `codebook_attention.md`:

   ```bash
   cp codebook_urgent.md codebook_attention.md
   ```

</div>

## 3 · Write your rules

Open `codebook_attention.md` in a text editor. The model gets exactly this text with every email. My version has five categories, and the model takes the first one that fits:

| Category | What it means | Notification |
| --- | --- | --- |
| `today_or_tomorrow` | Something happens or is due today or tomorrow | yes |
| `student` | The sender is a student | yes |
| `personal_request` | A person asks me for something specific | yes |
| `routine_admin` | An office or a system wants a formality | no |
| `other` | Everything else, above all messages to many people | no |

Four lines in the file steer the script itself, not the model:

| Line | What it does |
| --- | --- |
| `Notify for: today_or_tomorrow, student, personal_request` | Which categories give a notification |
| `Always notify senders: @stud.unibas.ch` | Address endings that always notify. The model is not asked for these. |
| `Think first: no` | Whether the model reasons before it answers. `yes` is slower. |
| `Model: gemma4:12b` | Which installed model is asked |

<div class="do" markdown="1">

1. Change the categories and their examples to fit your own mail. Each category needs a line of the form `- **name**: what it means`.
2. Put the categories that should notify you on the `Notify for:` line.
3. Put address endings that should always notify on the `Always notify senders:` line, or delete the line.

</div>

Keep the categories concrete. A small model follows a list of concrete categories better than rules with exceptions, and it can overlook the sender’s address. What can be checked exactly, such as an address ending, is better checked by the script.

## 4 · Try it by hand

<div class="do" markdown="1">

1. With Ollama running, in the private folder:

   ```bash
   /usr/bin/python3 notify_one.py --no-notify --sender="Course Administration <courses@uni-example.org>" --subject="Enter grades by 5 February" --body="Please enter all grades in the campus system by 5 February 2027."
   ```

   The first time, macOS may offer to install Apple’s developer tools: accept. The answer should be:

   ```text
   Using gemma4:12b via Ollama at http://localhost:11434 (runs on this computer)
   routine_admin (ok, quiet): Enter grades by 5 February
   ```

2. Try three more. With my rules, each should give the label under it. A different label on your computer is a reason to look at the rules, not an error in the setup.

   ```bash
   /usr/bin/python3 notify_one.py --no-notify --sender="Felix Braun <felix.braun@uni-example.org>" --subject="Absage" --body="Ich muss unser Treffen morgen um 11 Uhr leider absagen."
   ```

   ```text
   today_or_tomorrow (ok, notify): Absage
   ```

   ```bash
   /usr/bin/python3 notify_one.py --no-notify --sender="Tim K <tim.k@mail-example.org>" --subject="Masterarbeit" --body="Ich schreibe meine Masterarbeit bei Ihnen und habe eine Frage zu den Daten."
   ```

   ```text
   student (ok, notify): Masterarbeit
   ```

   ```bash
   /usr/bin/python3 notify_one.py --no-notify --sender="Library <library@uni-example.org>" --subject="Platforms back online" --body="Dear all, the publisher platforms are available again. No action is needed."
   ```

   ```text
   other (ok, quiet): Platforms back online
   ```

3. Run one of them again without `--no-notify`. A notification should appear. If none appears, allow notifications for **Script Editor** in **System Settings**, under **Notifications**.

</div>

<div class="check" markdown="1">

Switch Wi-Fi off and run one test again. It still works: nothing leaves the computer.

</div>

Then write three or four test emails of your own kind, one per category, and try them the same way. If a label is wrong, change the rules, not the email.

## 5 · Connect Apple Mail

<div class="do" markdown="1">

1. Add your university account to Apple Mail as an Exchange account. For the University of Basel: [setup instructions](https://its.unibas.ch/en/manuals/e-mail-calender/setup-e-mail-access/).
2. Open `mail_rule.applescript` in a text editor and change two lines near the top:

   ```text
   property notifierFolder : "/Users/YOURNAME/email-triage-private"
   property onlyAccount : ""
   ```

   Replace `YOURNAME` with your user name; the command `whoami` in Terminal shows it. If Mail holds several accounts, put the name of the one to watch between the quotes of `onlyAccount`, exactly as Mail shows it.

3. Put the script where Mail looks for it. In Terminal, in the private folder:

   ```bash
   mkdir -p ~/Library/"Application Scripts"/com.apple.mail
   osacompile -o ~/Library/"Application Scripts"/com.apple.mail/mail_rule.scpt mail_rule.applescript
   ```

   Finder hides that folder, so Terminal is the easy way. An error message here means a typing mistake in the script. Run the second command again after every change to the script.

4. Create the rule. In Mail: **Settings**, **Rules**, **Add Rule**. Condition: **Every Message**, or **Account** is your university account if Mail holds several. Action: **Run AppleScript**, and choose `mail_rule`. When Mail asks whether to apply the rule to the messages you already have, choose **Don’t Apply**.

</div>

## 6 · Set the notifications

All of this is in **System Settings**, under **Notifications**.

<div class="do" markdown="1">

1. Switch off the notifications of Mail and of Outlook. Otherwise every email still announces itself.
2. Open **Script Editor** in the list: the notifier’s notifications appear under this name. Allow notifications, and set **Alert Style** to **Persistent**. The notification then stays until you click it; otherwise it disappears after a few seconds.

</div>

## 7 · Test it live

<div class="do" markdown="1">

1. Select one email in Mail and choose **Message**, then **Apply Rules**.
2. Send yourself an email.

</div>

<div class="check" markdown="1">

Each of the two appears in `output/attention_log.csv` in the private folder within about half a minute. The file `output/mail_rule.log` shows what Mail did.

</div>

**If nothing happens**, check in this order:

1. Does the script work without Mail? Run a command from step 4 again. An error message there is the cause.
2. Did Mail run the rule? Select an email, choose **Message**, then **Apply Rules**, and look for `output/mail_rule.log`. No such file: Mail did not run the script. Check that the rule is ticked and that `mail_rule` is chosen in it, then quit Mail and open it again.
3. A file `mail_rule_problem.txt` in your home folder means that the folder in the first line of the script is wrong.
4. `mail_rule.log` exists: its lines show what happened. A Python error message there is the cause.

## 8 · Check the log every week

Open `output/attention_log.csv`. It has one row per email.

- The column `note` starts with `notify` or `quiet`: whether this email gave a notification.
- A `quiet` row that you would have wanted to see: add or sharpen a rule for this kind of email.
- A row with `failed`: the model gave no usable answer, and you got a notification. The column `note` shows what it answered.
- A row with `rule`: the sender’s address is on the `Always notify senders:` line, so the model was not asked.
- A row with `unread`: Mail handed over no text, so the model was not asked and you got a notification to check the email yourself.
- `evidence_found = no`: the quote the model gave is not in the email. Treat that label with suspicion.

The log holds senders and subjects. Do not upload it anywhere.

## Good to know

- It works only while the Mac is awake, Mail is open and Ollama is running. If the model is not running, every email gives the notification “Check this email: the model gave no answer”.
- For an email that has just arrived, what Mail hands the script is often unreadable. The script then looks into the inbox itself, for unread emails of the last two days that it has not handled before. So the first run, or the first email after a night, can bring several notifications at once, and an email that you read somewhere else within the first seconds is skipped.
- An email can contain text that tries to steer the label. The model can only choose one of your categories and the script only notifies, so the worst case is one wrong notification or one missed.
- To stop it, untick the rule in Mail.
- To try another model, install it with Ollama and change the `Model:` line. The log then says which model answered, so you can compare two models on the same emails.
- The folder also holds a measuring exercise (`README.md`): the model labels 40 invented emails and you compare its labels with your own.

## Windows with classic Outlook (not tested)

**This part has never been run on a Windows computer.** The logic was checked with stand-ins for Outlook and for the Windows notification. The real Outlook and the real notification were never tried. Give it a test day before you rely on it.

**You need:** classic Outlook, the one with a **File** menu at the top left (the new Outlook for Windows cannot be reached by scripts), [Ollama](https://ollama.com) and [uv](https://docs.astral.sh/uv/).

<div class="do" markdown="1">

1. Install the model as in step 1: `ollama pull gemma4:12b`.
2. [Download the files](downloads/email-triage.zip), unzip them and copy the folder to `C:\Users\YOURNAME\email-triage-private`. Not into Documents or Desktop: on many university computers these are synced to OneDrive.
3. In that folder, copy `codebook_urgent.md` over `codebook_attention.md` and write your rules as in step 3.
4. Try one email by hand. With Ollama running, open a terminal in the private folder:

   ```text
   uv run notify_one.py --sender="Felix Braun <felix.braun@uni-example.org>" --subject="Absage" --body="Ich muss unser Treffen morgen um 11 Uhr leider absagen."
   ```

   The terminal should print `today_or_tomorrow (ok, notify): Absage` and a notification should appear. If the terminal prints `NOTIFY (Windows showed no notification)` instead, look in **Settings**, **System**, **Notifications**: notifications must be on, also for **Windows PowerShell**, and “Do not disturb” must be off.

5. Start the watcher. With classic Outlook open, double-click `start_outlook_watch.bat`. The first start downloads one package (pywin32). Leave the window open.
6. Send yourself an email. Within about a minute a line appears in the window and in `output\attention_log.csv`.
7. Silence Outlook’s own notifications. In Outlook: **File**, **Options**, **Mail**, **Message arrival**, and untick “Display a Desktop Alert”.

</div>

Then check the log every week, as in step 8.

- The watcher looks at the Inbox every 30 seconds and changes nothing in Outlook. Emails that an Outlook rule moves to another folder at once are not seen.
- It only handles emails that arrive while it runs. For the emails that came in while it was off: `uv run outlook_watch.py --catch-up 20`.
- Outlook may ask whether a program may access your email addresses. That is Outlook’s own protection, and how often it asks depends on how IT set up the computer. If it asks for every email, the watcher is not usable on that computer. Do not switch the protection off; ask IT.
- If every email gives “No local model server found” although Ollama runs, a proxy setting of the computer may be in the way. This is not solved.
