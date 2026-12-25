"""Weekly digest of funding calls, calls for papers, conferences and jobs.

  python digest.py collect   gather new items -> out/prompt.txt, out/items.md
  python digest.py send      email out/digest.md (or the unscored items) and archive it

Settings come from environment variables (GitHub secrets):
  GMAIL_ADDRESS, GMAIL_APP_PASSWORD, DIGEST_TO (defaults to GMAIL_ADDRESS)
"""
import datetime as dt
import email
import email.header
import email.utils
import hashlib
import html
import imaplib
import json
import os
import re
import smtplib
import sys
from email.message import EmailMessage
from pathlib import Path

import feedparser
import yaml

ROOT = Path(__file__).parent
OUT = ROOT / "out"
SEEN = ROOT / "seen.json"
DIGESTS = ROOT / "digests"
KEEP_DAYS = 120


def today():
    return dt.date.today().isoformat()


def plain(text):
    text = re.sub(r"(?is)<(script|style).*?</\1>", " ", text or "")
    text = re.sub(r"(?i)<br\s*/?>|</p>|</li>|</h\d>", "\n", text)
    text = html.unescape(re.sub(r"<[^>]+>", " ", text))
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    return re.sub(r"\n\s*\n+", "\n\n", text).strip()


def load_seen():
    if SEEN.exists():
        return json.loads(SEEN.read_text())
    return {}


def save_seen(seen):
    cutoff = (dt.date.today() - dt.timedelta(days=KEEP_DAYS)).isoformat()
    seen = {k: v for k, v in seen.items() if v >= cutoff}
    SEEN.write_text(json.dumps(seen, indent=1, sort_keys=True))


def key(*parts):
    return hashlib.sha1("|".join(p or "" for p in parts).encode()).hexdigest()[:16]


def from_feeds(feeds, seen):
    items = []
    for feed in feeds or []:
        parsed = feedparser.parse(feed["url"])
        if parsed.bozo and not parsed.entries:
            items.append(f"## Feed could not be read: {feed['name']}\n{feed['url']}\n")
            continue
        for entry in parsed.entries:
            k = key(entry.get("link"), entry.get("title"))
            if k in seen:
                continue
            seen[k] = today()
            summary = plain(entry.get("summary", ""))[:1500]
            items.append(f"## {entry.get('title', '(no title)')}\nFeed: {feed['name']}\n"
                         f"Link: {entry.get('link', '')}\n\n{summary}\n")
    return items


def decode(value):
    return str(email.header.make_header(email.header.decode_header(value or "")))


def body_of(msg):
    parts = msg.walk() if msg.is_multipart() else [msg]
    plain_text, html_text = None, None
    for part in parts:
        if part.get_content_maintype() != "text" or part.get_filename():
            continue
        payload = part.get_payload(decode=True) or b""
        text = payload.decode(part.get_content_charset() or "utf-8", "replace")
        if part.get_content_subtype() == "plain" and plain_text is None:
            plain_text = text
        elif part.get_content_subtype() == "html" and html_text is None:
            html_text = text
    return plain(plain_text if plain_text else html_text or "")


def from_mailbox(cfg, seen):
    address, password = os.environ.get("GMAIL_ADDRESS"), os.environ.get("GMAIL_APP_PASSWORD")
    if not (address and password):
        return ["## Mailbox skipped: GMAIL_ADDRESS or GMAIL_APP_PASSWORD is not set\n"]
    since = (dt.date.today() - dt.timedelta(days=cfg.get("days", 8))).strftime("%d-%b-%Y")
    items = []
    with imaplib.IMAP4_SSL("imap.gmail.com") as imap:
        imap.login(address, password)
        imap.select(cfg.get("folder", "INBOX"), readonly=True)
        _, data = imap.search(None, "SINCE", since)
        for num in data[0].split():
            _, msg_data = imap.fetch(num, "(RFC822)")
            msg = email.message_from_bytes(msg_data[0][1])
            k = key(msg.get("Message-ID"), msg.get("Subject"))
            if k in seen:
                continue
            seen[k] = today()
            text = body_of(msg)[: cfg.get("max_chars_per_message", 6000)]
            items.append(f"## Newsletter: {decode(msg.get('Subject'))}\n"
                         f"From: {decode(msg.get('From'))}\nDate: {msg.get('Date')}\n\n{text}\n")
    return items


def collect():
    cfg = yaml.safe_load((ROOT / "sources.yml").read_text()) or {}
    seen = load_seen()
    items = from_feeds(cfg.get("feeds"), seen)
    if cfg.get("mailbox"):
        items += from_mailbox(cfg["mailbox"], seen)
    OUT.mkdir(exist_ok=True)
    (OUT / "items.md").write_text("\n".join(items) or "(no new items this week)\n")
    last = sorted(DIGESTS.glob("*.md"))
    previous = last[-1].read_text() if last else "(none yet)"
    prompt = "\n\n".join([
        (ROOT / "prompt.md").read_text(),
        "=== MY PROFILE ===\n" + (ROOT / "profile.md").read_text(),
        "=== LAST WEEK'S DIGEST ===\n" + previous,
        "=== THIS WEEK'S NEW ITEMS ===\n" + (OUT / "items.md").read_text(),
    ])
    (OUT / "prompt.txt").write_text(prompt)
    save_seen(seen)
    print(f"{len(items)} new items, prompt is {len(prompt)} characters")


def send():
    scored = OUT / "digest.md"
    if scored.exists() and scored.read_text().strip():
        body = scored.read_text()
        subject = f"Weekly digest {today()}"
    else:
        body = ("Codex did not score this week's items (the free allowance may be used up, "
                "or the login needs a re-seed). Here is the unscored list.\n\n"
                + (OUT / "items.md").read_text())
        subject = f"Weekly digest {today()} (unscored)"
    DIGESTS.mkdir(exist_ok=True)
    (DIGESTS / f"{today()}.md").write_text(body)
    address, password = os.environ.get("GMAIL_ADDRESS"), os.environ.get("GMAIL_APP_PASSWORD")
    if not (address and password):
        print("No Gmail settings: digest archived but not emailed")
        return
    msg = EmailMessage()
    msg["Subject"], msg["From"] = subject, address
    msg["To"] = os.environ.get("DIGEST_TO") or address
    msg.set_content(body)
    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(address, password)
        smtp.send_message(msg)
    print(f"Sent: {subject}")


if __name__ == "__main__":
    {"collect": collect, "send": send}[sys.argv[1]]()
