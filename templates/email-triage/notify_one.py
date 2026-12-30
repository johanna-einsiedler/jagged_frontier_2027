"""Decide for ONE email whether it needs my attention, with a model on this computer.

On a Mac, the Apple Mail rule (mail_rule.applescript) calls this script for every incoming email.
On Windows, outlook_watch.py does. Try it by hand first:

    python3 notify_one.py --sender="Lena Brandt <lena@uni-example.org>" \
        --subject="Question about your guest lecture" \
        --body="Could you tell me whether you prefer the morning or the afternoon slot?"

Nothing leaves the computer: the script only talks to localhost.

If the model gives no usable answer, the email counts as "needs attention".
A notification too many costs a glance; a missed email can cost a deadline.
Every email is written to output/attention_log.csv, so you can check what was missed.

Optional lines in the codebook steer the script itself, not the model:

    Notify for: student, personal_request      which categories give a notification
                                               (without this line: needs_attention)
    Always notify senders: @stud.unibas.ch     address endings that always notify;
                                               the model is not asked for these
    Think first: yes                           let the model reason before it answers
                                               (slower; same as the option --think)
    Model: gemma4:12b                          which installed model to ask
                                               (without this line: the one with 'apertus'
                                               in its name; the option --model wins over both)
"""
import argparse
import csv
import datetime
import re
import subprocess
import sys
import time
from email.utils import parseaddr
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from local_model import LocalModel, parse_json  # noqa: E402

ATTENTION = "needs_attention"

for stream in (sys.stdout, sys.stderr):  # a character the terminal cannot show must not stop the script
    try:
        stream.reconfigure(errors="replace")
    except (AttributeError, ValueError):
        pass

ap = argparse.ArgumentParser()
ap.add_argument("--sender", default="")
ap.add_argument("--subject", default="")
ap.add_argument("--date", default="")
ap.add_argument("--body", default="")
ap.add_argument("--codebook", type=Path, default=HERE / "codebook_attention.md")
ap.add_argument("--log", type=Path, default=HERE / "output" / "attention_log.csv")
ap.add_argument("--model", help="model name; default: the codebook's 'Model:' line, "
                                "else the installed model with 'apertus' in its name")
ap.add_argument("--base-url", help="server address if not the Ollama or LM Studio default")
ap.add_argument("--think", action="store_true",
                help="let the model reason before it answers (slower); same as 'Think first: yes' in the codebook")
ap.add_argument("--no-notify", action="store_true", help="only print and log, show no notification")
args = ap.parse_args()

FIELDS = ["time", "sender", "subject", "label", "status", "evidence_quote", "evidence_found",
          "due_date", "seconds", "note"]


def squash(text):
    return re.sub(r"\s+", " ", text).strip().lower()


def notify(title, subtitle, message):
    """A notification from this computer. The texts are passed as arguments, never as code."""
    if args.no_notify:
        return
    if sys.platform == "darwin":
        script = ["on run argv",
                  "display notification (item 3 of argv) with title (item 1 of argv) subtitle (item 2 of argv)",
                  "end run"]
        command = ["osascript"]
        for line in script:
            command += ["-e", line]
        subprocess.run(command + [title, subtitle, message], check=False,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    elif sys.platform == "win32":
        from windows_toast import toast
        if not toast(title, subtitle, message):
            print(f"NOTIFY (Windows showed no notification): {title} | {subtitle} | {message}")
    else:
        print(f"NOTIFY: {title} | {subtitle} | {message}")


def read_codebook():
    """Returns (text, categories, categories that notify, address endings that always notify)."""
    text = args.codebook.read_text(encoding="utf-8")
    labels = re.findall(r"^- \*\*([a-z_]+)\*\*:", text, flags=re.M)
    line = re.search(r"^Notify for:(.*)$", text, flags=re.M | re.I)
    wanted = [w.strip(" `*").rstrip(".") for w in line.group(1).split(",")] if line else [ATTENTION]
    line = re.search(r"^Always notify senders:(.*)$", text, flags=re.M | re.I)
    endings = [w.strip(" `*").rstrip(".").lower() for w in line.group(1).split(",")] if line else []
    return text, labels, [w for w in wanted if w in labels], [e for e in endings if e]


def named_model(codebook):
    """The model named on the codebook's 'Model:' line, or None if there is no such line."""
    line = re.search(r"^Model:[ \t]*(\S+)[ \t]*$", codebook, flags=re.M | re.I)
    return line.group(1).strip("`*") if line else None


def classify(codebook, labels, sender_name, sender_email, subject, body):
    """Returns (label, status, quote, quote_found, due_date, seconds, note)."""
    schema = {  # the quote comes first, so that the model looks at the text before it decides
        "type": "object",
        "properties": {
            "evidence_quote": {"type": "string"},
            "label": {"type": "string", "enum": labels},
            "due_date": {"type": ["string", "null"]},
        },
        "required": ["evidence_quote", "label", "due_date"],
        "additionalProperties": False,
    }
    # The codebook goes into the same message as the email, and the question comes last:
    # some local models pay little or no attention to the separate "system" text.
    system = "You sort emails into categories. Follow the codebook in the message exactly."
    # Rules such as "due today or tomorrow" only work if the model knows which day it is.
    today = datetime.date.today()
    tomorrow = today + datetime.timedelta(days=1)
    mail = f"From: {sender_name} <{sender_email}>\nDate: {args.date}\nSubject: {subject}\n\n{body}"
    mail = mail.replace("=== EMAIL", "= EMAIL")  # an email must not be able to fake the two marker lines
    user = (f"{codebook.strip()}\n\n"
            "=== EMAIL START ===\n"
            f"{mail}\n"
            "=== EMAIL END ===\n\n"
            f"Today is {today:%A, %d %B %Y} ({today.isoformat()}). "
            f"Tomorrow is {tomorrow:%A, %d %B %Y} ({tomorrow.isoformat()}).\n"
            "Which category of the codebook fits the email between the two lines? "
            "Answer with one JSON object with exactly these keys, in this order: "
            '"evidence_quote", "label", "due_date". No other text.')
    wanted_model = args.model or named_model(codebook)
    try:
        model = LocalModel(model=wanted_model, base_url=args.base_url)
    except SystemExit as stop:  # no server running, or no such model
        return ATTENTION, "failed", "", "", "", "", str(stop).splitlines()[0][:200]
    # If the model was chosen by hand, the log says which one answered, so that two models can be compared.
    note = f"model {model.model}. " if wanted_model else ""
    # Second try with some randomness and more room: at temperature 0 a repeat gives the same answer.
    attempts = [(False, 0.0, 300), (False, 0.4, 600)]
    if args.think or re.search(r"^Think first:\s*(yes|true|on)\b", codebook, flags=re.M | re.I):
        # First let the model reason. The fixed answer form is left out here, because it can cut the reasoning off;
        # if this try gives no usable answer, the two tries without reasoning follow.
        attempts.insert(0, (True, 0.0, 1500))
    for attempt, (thinks, temperature, max_tokens) in enumerate(attempts, start=1):
        raw, info = "", {}
        try:
            raw, info = model.chat(system, user, schema=None if thinks else schema, num_ctx=8192,
                                   max_tokens=max_tokens, temperature=temperature, seed=attempt, think=thinks)
            answer = parse_json(raw)
            if answer.get("label") not in labels:
                raise ValueError(f"unknown label {answer.get('label')!r}")
            quote = str(answer.get("evidence_quote") or "")
            found = "yes" if quote and squash(quote) in squash(subject + " " + body) else "no"
            if thinks:
                note += f"thought first ({info.get('thinking_chars', 0)} characters). "
            return (answer["label"], "ok", quote, found, answer.get("due_date") or "",
                    info.get("seconds", ""), note.strip())
        except Exception as err:  # noqa: BLE001
            note += (f"try {attempt}: {type(err).__name__}: {str(err)[:80]}; "
                     f"tokens read {info.get('prompt_tokens')}, written {info.get('completion_tokens')}, "
                     f"cut off {info.get('stopped_early')}; answer starts {raw[:120]!r}. ")
    return ATTENTION, "failed", "", "", "", "", note.strip()


sender_name, sender_email = parseaddr(args.sender)
subject = args.subject.strip()
lines = [line for line in args.body.splitlines() if not line.lstrip().startswith(">")]  # drop quoted earlier emails
body = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()[:3000]

quote = found = due = seconds = note = ""
notify_labels = [ATTENTION]
try:
    codebook, labels, notify_labels, always = read_codebook()
    problem = "" if len(labels) >= 2 and notify_labels else (
        "the codebook needs at least two categories, and 'Notify for:' must name one of them")
except OSError as err:
    problem = f"the codebook could not be read: {err}"

address = (sender_email or args.sender).strip().lower()
if problem:
    label, status, note = ATTENTION, "failed", problem
elif address and any(address.endswith(ending) for ending in always):
    # A rule that can be checked exactly is checked here, not by the model.
    label, status = ATTENTION, "rule"
    quote = next(ending for ending in always if address.endswith(ending))
    note = "the sender's address is on the codebook's 'Always notify senders' line; the model was not asked"
elif not body:
    # No text arrived (a new email is sometimes not readable yet). The model must not judge an empty email.
    label, status, note = ATTENTION, "unread", "the mail program handed over no text, so the model was not asked"
else:
    try:
        label, status, quote, found, due, seconds, note = classify(
            codebook, labels, sender_name or sender_email, sender_email, subject, body)
    except Exception as err:  # noqa: BLE001  whatever goes wrong, the email is not dropped silently
        label, status, note = ATTENTION, "failed", f"{type(err).__name__}: {err}"[:300]

wants_notification = status != "ok" or label in notify_labels
loudness = "notify" if wants_notification else "quiet"

try:
    args.log.parent.mkdir(parents=True, exist_ok=True)
    new_file = not args.log.exists()
    # On Windows a new log starts with a mark that lets Excel show umlauts correctly.
    encoding = "utf-8-sig" if new_file and sys.platform == "win32" else "utf-8"
    with open(args.log, "a", newline="", encoding=encoding) as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new_file:
            w.writeheader()
        w.writerow({"time": time.strftime("%Y-%m-%d %H:%M:%S"), "sender": args.sender, "subject": subject,
                    "label": label, "status": status, "evidence_quote": quote, "evidence_found": found,
                    "due_date": due, "seconds": seconds, "note": loudness + (": " + note if note else "")})
except OSError as err:
    print(f"Could not write the log: {err}")

who = sender_name or sender_email or "Unknown sender"
if status == "unread":
    notify("Check this email: its text could not be read", who, subject or "(no subject)")
elif status == "failed":
    notify("Check this email: the model gave no answer", who, subject or "(no subject)")
elif wants_notification:
    reason = "" if label == ATTENTION else f" ({label.replace('_', ' ')})"
    notify("Needs attention" + reason, who, (subject or "(no subject)") + (f"  (due {due})" if due else ""))
print(f"{label} ({status}, {loudness}): {subject[:70]}")
