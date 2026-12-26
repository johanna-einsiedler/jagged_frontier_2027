"""Turn an exported mailbox (.mbox) into data/inbox_mine.csv, ready to label and classify.

Export a mailbox first:
  Apple Mail:   select a mailbox -> Mailbox -> Export Mailbox ...  (the file is the 'mbox' inside the exported folder)
  Thunderbird:  right-click a folder -> Export (built in from version 128; older: add-on ImportExportTools NG)
  Gmail:        takeout.google.com -> Mail -> choose one label -> export as mbox

Run:   uv run import_mbox.py ~/Desktop/INBOX.mbox/mbox --newest 40

The file stays on your computer. data/inbox_mine.csv is listed in .gitignore.
"""
import argparse
import csv
import html
import mailbox
import re
from email.header import decode_header, make_header
from email.utils import parseaddr, parsedate_to_datetime
from pathlib import Path

ap = argparse.ArgumentParser()
ap.add_argument("mbox", type=Path)
ap.add_argument("--newest", type=int, default=40, help="how many of the newest emails to take")
ap.add_argument("--output", type=Path, default=Path(__file__).parent / "data" / "inbox_mine.csv")
args = ap.parse_args()
if not args.mbox.is_file():
    raise SystemExit(f"{args.mbox} is not a file. For Apple Mail, point to the file called 'mbox' inside the exported folder.")


def header(msg, name):
    try:
        return str(make_header(decode_header(msg.get(name, ""))))
    except Exception:
        return str(msg.get(name, ""))


def body_text(msg):
    """The plain-text part; if there is only HTML, the text without the tags."""
    plain, rich = None, None
    for part in msg.walk():
        if part.get_content_maintype() != "text" or part.get_filename():
            continue
        try:
            text = part.get_payload(decode=True).decode(part.get_content_charset() or "utf-8", errors="replace")
        except Exception:
            continue
        if part.get_content_subtype() == "plain" and plain is None:
            plain = text
        elif part.get_content_subtype() == "html" and rich is None:
            rich = html.unescape(re.sub(r"<(script|style).*?</\1>|<[^>]+>", " ", text, flags=re.S | re.I))
    text = plain if plain and plain.strip() else (rich or "")
    lines = [l for l in text.splitlines() if not l.lstrip().startswith(">")]  # drop quoted earlier emails
    return re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()[:3000]


rows = []
for msg in mailbox.mbox(str(args.mbox)):
    try:
        when = parsedate_to_datetime(msg.get("Date"))
        date, sort_key = when.strftime("%Y-%m-%d"), when.timestamp()
    except Exception:
        date, sort_key = "", 0
    name, addr = parseaddr(header(msg, "From"))
    rows.append((sort_key, {"date": date, "sender_name": name or addr, "sender_email": addr,
                            "subject": header(msg, "Subject"), "body": body_text(msg), "my_label": ""}))
rows = [r for _, r in sorted(rows, key=lambda x: x[0], reverse=True)[:args.newest]]
args.output.parent.mkdir(parents=True, exist_ok=True)
with open(args.output, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["id", "date", "sender_name", "sender_email", "subject", "body", "my_label"])
    w.writeheader()
    for i, r in enumerate(rows, 1):
        w.writerow({"id": i, **r})
print(f"Wrote {len(rows)} emails to {args.output}")
print("Next: open the file, fill in my_label for each email, then run\n  uv run classify.py --input data/inbox_mine.csv")
