# A notification only for emails that need you

Every incoming email is read by a small model on your own computer. If the email needs your attention, you get a notification. If not, nothing happens. No email is moved, hidden or marked, and nothing leaves the computer: the scripts only talk to `localhost`.

**Status (30 December 2026):** the Mac setup runs on one Mac with Apple Mail. The model `gemma4:12b` with the rules in `codebook_urgent.md` gave the expected label for a handful of test emails; that is a try-out, not a measurement. A smaller model (Apertus 8B) mislabelled several of the same emails. Everything else was tested with a stand-in model server and invented emails. Section 4 was never run on a Windows computer.

| File | What it is |
| --- | --- |
| `codebook_attention.md` | The two categories, `needs_attention` and `irrelevant`, and the rules for unclear cases. The model gets exactly this text. |
| `codebook_urgent.md` | A stricter example with five categories, of which three notify: due today or tomorrow, from a student, a specific request to me. It also shows the lines that steer the script instead of the model: `Notify for:`, `Always notify senders:`, `Think first:` and `Model:`. It names `gemma4:12b` as its model, so install that model first or change the line. To use the file, copy it over `codebook_attention.md` in your private folder. |
| `notify_one.py` | Judges ONE email, writes it to the log and shows the notification. If the model gives no usable answer, the email counts as "needs attention". |
| `mail_rule.applescript` | Mac: the Apple Mail rule that hands each new email to `notify_one.py`. |
| `outlook_watch.py` | Windows: watches the inbox of classic Outlook and hands each new email to `notify_one.py`. |
| `windows_toast.py` | Windows: shows the notification. |
| `start_outlook_watch.bat` | Windows: double-click to start the watcher. |
| `data/inbox_synthetic_attention.csv` | The 40 invented emails with the two labels, for a first test. |

Outlook on the Mac cannot be scripted, so Apple Mail does the listening (sections 2 and 3). You keep reading your mail in Outlook. On Windows, classic Outlook can be scripted (section 4).

## 1. Measure before you switch it on

1. On the invented inbox:
   ```bash
   uv run classify.py --codebook codebook_attention.md --input data/inbox_synthetic_attention.csv --output output/labels_attention.csv
   uv run agreement.py --input data/inbox_synthetic_attention.csv --model-labels output/labels_attention.csv
   ```
2. On your own emails: import a mailbox as in `README.md`, step 5, fill the column `my_label` with `needs_attention` or `irrelevant`, and run the same two commands with `--input data/inbox_mine.csv`.

The number that matters is the **recall for `needs_attention`**: of the emails that needed you, how many did the model find? A missed email costs more than a notification too many. Rows marked `FAILED` become notifications in the live setup.

## 2. Set it up on a Mac (once)

1. **Make a private copy.** Copy this whole folder to `~/email-triage-private`, directly in your home folder. Not in Documents, Desktop or a cloud folder, and not in a folder that an AI tool can read: the log will hold senders and subjects.
2. **Try it by hand.** With Ollama (or LM Studio) running, in the private folder:
   ```bash
   python3 notify_one.py --sender="Lena Brandt <lena@uni-example.org>" --subject="Question about your guest lecture" --body="Could you tell me whether you prefer the morning or the afternoon slot?"
   ```
   You should see a notification "Needs attention". If none appears, allow notifications for **Script Editor** in System Settings, under Notifications.
3. **Add your university account to Apple Mail** as an Exchange account. For the University of Basel: https://its.unibas.ch/en/manuals/e-mail-calender/setup-e-mail-access/
4. **Prepare the rule script.** Open `mail_rule.applescript` in a text editor. In the line `property notifierFolder`, replace `YOURNAME` so that the path points to your private folder. If Mail holds several accounts, put the name of the one to watch into `property onlyAccount`, as Mail shows it. Save the file. Then, in Terminal, in the private folder:
   ```bash
   mkdir -p ~/Library/"Application Scripts"/com.apple.mail
   osacompile -o ~/Library/"Application Scripts"/com.apple.mail/mail_rule.scpt mail_rule.applescript
   ```
   This puts the script where Mail looks for it. Finder hides that folder, so Terminal is the easy way. An error message here means a typing mistake in the script. Run the second command again after every change to the script.
5. **Create the rule.** In Mail: Settings, Rules, Add Rule. Condition: Every Message, or Account is your university account if Mail holds several. Action: Run AppleScript, and choose `mail_rule`. When Mail asks whether to apply the rule to the messages you already have, choose Don't Apply.
6. **Set the notifications.** In System Settings, under Notifications, switch off Mail and Outlook. Leave Script Editor on. A notification disappears after a few seconds; to make it stay until you click it, set the Alert Style of Script Editor to Persistent.
7. **Test it.** Select one email in Mail and choose Message, then Apply Rules. Then send yourself an email. Each one should appear in `output/attention_log.csv` within about half a minute.

**If nothing happens** (no notification and no `output/attention_log.csv` in the private folder), check in this order:

1. Does the script work without Mail? Run the command from step 2 again, with `/usr/bin/python3` in place of `python3`: that is the Python that Mail uses. An error message here is the cause.
2. Did Mail run the rule? Select an email, choose Message, then Apply Rules, and look for `output/mail_rule.log` in the private folder. No such file: Mail did not run the script. Check that the rule is ticked and that `mail_rule` is chosen in it, then quit Mail and open it again.
3. A file `mail_rule_problem.txt` in your home folder means that the folder in the first line of the script is wrong.
4. `mail_rule.log` exists: its lines show what happened. A Python error message there is the cause.

## 3. Check the log every week

Open `output/attention_log.csv`.

- A row with `irrelevant` that you would have wanted to see: add a rule for this kind of email to `codebook_attention.md`.
- The column `note` starts with `notify` or `quiet`: whether this email gave a notification.
- A row with `failed`: the column `note` shows what the model answered.
- A row with `rule`: the sender's address is on the codebook's `Always notify senders:` line, so the model was not asked.
- A row with `unread`: the mail program handed over no text, so the model was not asked and you got a notification to check the email yourself. This happens when the text of an email does not load in time, and for emails without any text.
- `evidence_found = no`: the model's quote is not in the email. Treat that label with suspicion.

## 4. Windows with classic Outlook

**Not tested on a Windows computer.** The logic was checked with stand-ins for Outlook and for the Windows notification. The real Outlook and the real notification were never tried. Give it a test day before you rely on it.

It needs **classic Outlook**, the one with a **File** menu at the top left. The new Outlook for Windows cannot be reached by scripts.

1. **Make a private copy.** Copy this whole folder to `C:\Users\YOURNAME\email-triage-private`. Not in Documents or Desktop (on many university computers these are synced to OneDrive), and not in a folder that an AI tool can read.
2. **Try one email by hand.** With Ollama (or LM Studio) running, open a terminal in the private folder:
   ```
   uv run notify_one.py --sender="Lena Brandt <lena@uni-example.org>" --subject="Question about your guest lecture" --body="Could you tell me whether you prefer the morning or the afternoon slot?"
   ```
   A notification "Needs attention" should appear. If the terminal prints `NOTIFY (Windows showed no notification)` instead, look in Settings, System, Notifications: notifications must be on, also for **Windows PowerShell**, and "Do not disturb" must be off.
3. **Start the watcher.** With classic Outlook open, double-click `start_outlook_watch.bat`, or run `uv run outlook_watch.py`. The first start downloads one package (pywin32). Leave the window open.
4. **Test it.** Send yourself an email. Within about a minute a line appears in the window and in `output\attention_log.csv`.
5. **Silence Outlook's own notifications.** In Outlook: File, Options, Mail, Message arrival, and untick "Display a Desktop Alert".

Then check the log every week, as in section 3.

- The watcher looks at the Inbox every 30 seconds and changes nothing in Outlook. Emails that an Outlook rule moves to another folder at once are not seen.
- It only handles emails that arrive while it runs. For the emails that came in while it was off: `uv run outlook_watch.py --catch-up 20`.
- Outlook may ask whether a program may access your email addresses. That is Outlook's own protection, and how often it asks depends on how IT set up the computer. If it asks for every email, the watcher is not usable on that computer. Do not switch the protection off; ask IT.
- If every email gives "No local model server found" although Ollama runs, a proxy setting of the computer may be in the way. This is not solved.

## Good to know

- It works only while the computer is awake, the mail program is open and the model is running. If the model is not running, every email gives the notification "Check this email: the model gave no answer".
- An email can contain text that tries to steer the label. The model can only choose one of the two labels, and the script only notifies, so the worst case is one wrong notification or one missed.
- Each email takes a few seconds. The mail program does not wait for it.
- Apertus 1.5 has a thinking mode, which the scripts keep switched off. To let the model reason before it answers, write `Think first: yes` in the codebook, or add `--think` when you run `notify_one.py` by hand. Each email then takes clearly longer. Whether the labels get better is something to measure, not to assume.
- The scripts ask the installed model with "apertus" in its name. To use another model that is installed on this computer, write a line such as `Model: gemma4:12b` in the codebook, or add `--model=gemma4:12b` when you run `notify_one.py` by hand. The log then says which model answered, so that two models can be compared on the same emails. If the named model is not installed, every email gives the notification "Check this email: the model gave no answer".
- A small model follows a list of concrete categories better than rules with exceptions, and it can overlook the sender's address. So let the script check what can be checked exactly: put address endings on the codebook's `Always notify senders:` line, and name the categories that should notify on its `Notify for:` line.
- On a Mac, what Mail hands the script for an email that has just arrived is often unreadable. The script then looks into the inbox itself, for unread emails of the last two days that it has not handled before, at most 25 at a time. Two things follow. An email that you read somewhere else within the first seconds is skipped. And the first run, or the first email after a night, can bring several notifications at once. The folder `output/seen` remembers which emails were handled.
