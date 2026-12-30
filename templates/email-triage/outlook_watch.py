# /// script
# requires-python = ">=3.9"
# dependencies = ["pywin32"]
# ///
"""Watch the inbox of classic Outlook on Windows.

Every new email is handed to notify_one.py, which asks the model on this computer
whether the email needs attention. Nothing leaves the computer.

Start it, with classic Outlook open and Ollama (or LM Studio) running:

    uv run outlook_watch.py

It only looks at emails that arrive while it runs. To also look at the 20 newest
emails that came in while it was off:

    uv run outlook_watch.py --catch-up 20

Stop it with Ctrl+C. It reads the inbox and changes nothing in Outlook.
It works with classic Outlook only: the new Outlook for Windows cannot be reached by scripts.

NOT TESTED ON WINDOWS. The logic was checked with a stand-in for Outlook. See NOTIFIER.md.
"""
import argparse
import os
import re
import subprocess
import sys
import time
from email.utils import parseaddr
from pathlib import Path

HERE = Path(__file__).resolve().parent
INBOX = 6                         # Outlook's number for the inbox folder
MAIL, MEETING_REQUEST = 43, 53    # Outlook's numbers for an email and a meeting request
LOOK = 50                         # how many of the newest inbox items each look covers
UNREADABLE = "[The text of this email could not be read by the script.]"

ap = argparse.ArgumentParser(description="Hand every new Outlook email to notify_one.py.")
ap.add_argument("--interval", type=int, default=30, help="seconds between two looks at the inbox (default 30)")
ap.add_argument("--catch-up", type=int, default=0, metavar="N",
                help="at the start, also handle the N newest emails that were not handled before")
ap.add_argument("--once", action="store_true", help="look once and stop; useful together with --catch-up")
ap.add_argument("--seen", type=Path, default=HERE / "output" / "outlook_seen.txt",
                help="file that remembers which emails were already handled")
ap.add_argument("--no-notify", action="store_true", help="only print and log, show no notification")
ap.add_argument("--model", help="passed on to notify_one.py")
ap.add_argument("--base-url", help="passed on to notify_one.py")
ap.add_argument("--codebook", type=Path, help="passed on to notify_one.py")
ap.add_argument("--log", type=Path, help="passed on to notify_one.py")
args = ap.parse_args()


def outlook_is_open():
    """Asking Outlook for its inbox would start Outlook in the background if it is closed. Check first."""
    try:
        listing = subprocess.run(["tasklist", "/FI", "IMAGENAME eq OUTLOOK.EXE", "/NH"],
                                 capture_output=True, text=True, timeout=20).stdout
        return "outlook.exe" in listing.lower()
    except (OSError, subprocess.SubprocessError):
        return True  # cannot tell, so try


def open_inbox():
    try:
        import win32com.client
    except ImportError:
        sys.exit("This script needs Windows and the package pywin32. Start it with:  uv run outlook_watch.py")
    if not outlook_is_open():
        raise RuntimeError("Classic Outlook is not open.")
    try:
        return win32com.client.Dispatch("Outlook.Application").GetNamespace("MAPI").GetDefaultFolder(INBOX)
    except Exception as err:  # noqa: BLE001
        raise RuntimeError(f"Could not reach classic Outlook ({type(err).__name__}). "
                           "If you only have the new Outlook: it cannot be reached by scripts.") from err


def newest(inbox, how_many):
    """The newest items of the inbox, newest first."""
    items = inbox.Items
    items.Sort("[ReceivedTime]", True)
    found, item = [], items.GetFirst()
    while item is not None and len(found) < how_many:
        found.append(item)
        item = items.GetNext()
    return found


def clean(value, limit):
    """Plain text without control characters, cut to a length that fits on a command line."""
    value = "" if value is None else str(value)
    value = value.replace("\r\n", "\n").replace("\r", "\n")
    value = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", " ", value)
    return value[:limit]


def read(item):
    """Sender, subject, date and text of one email. Each field is read alone: one unreadable field does not lose the email."""
    def get(name, fallback=""):
        try:
            return getattr(item, name)
        except Exception:  # noqa: BLE001  Outlook refused or the field does not exist
            return fallback

    name = clean(get("SenderName"), 200).replace('"', "").replace("\\", "").strip()
    address = clean(get("SenderEmailAddress"), 300).strip()
    if "@" not in address:  # inside the organisation Outlook gives an internal address instead
        try:
            address = clean(item.Sender.GetExchangeUser().PrimarySmtpAddress, 300).strip()
        except Exception:  # noqa: BLE001
            address = ""
    if "@" not in address or re.search(r"[\s<>]", address):
        address = ""
    sender = f'"{name}" <{address}>' if name and address else (address or name)
    received = get("ReceivedTime")
    try:
        date = received.strftime("%Y-%m-%d %H:%M")
    except Exception:  # noqa: BLE001
        date = clean(received, 40)
    return sender, clean(get("Subject"), 300), date, clean(get("Body", UNREADABLE), 6000)


def handle(item):
    """Run notify_one.py for one email. If that fails, say so: no email is dropped silently."""
    sender, subject, date, body = read(item)
    command = [sys.executable, str(HERE / "notify_one.py"),
               f"--sender={sender}", f"--subject={subject}", f"--date={date}", f"--body={body}"]
    for flag, value in (("--model", args.model), ("--base-url", args.base_url),
                        ("--codebook", args.codebook), ("--log", args.log)):
        if value:
            command.append(f"{flag}={value}")
    if args.no_notify:
        command.append("--no-notify")
    problem = ""
    try:
        done = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", errors="replace",
                              timeout=600, env=dict(os.environ, PYTHONIOENCODING="utf-8:replace"))
        line = (done.stdout.strip().splitlines() or [""])[-1]
        if done.returncode != 0:
            problem = "notify_one.py stopped with an error: " + (done.stderr.strip().splitlines() or ["?"])[-1][:200]
    except subprocess.TimeoutExpired:
        problem = "notify_one.py gave no answer within 10 minutes"
    except OSError as err:
        problem = f"notify_one.py could not be started: {err}"
    if problem:
        line = f"NOT CHECKED: {subject[:70]}  ({problem})"
        if not args.no_notify:
            try:
                from windows_toast import toast
                toast("Check this email: the script failed", parseaddr(sender)[0] or sender or "Unknown sender",
                      subject or "(no subject)")
            except Exception:  # noqa: BLE001
                pass
    print(time.strftime("%H:%M:%S"), line, flush=True)


def load_seen():
    try:
        return [line.strip() for line in args.seen.read_text(encoding="utf-8").splitlines() if line.strip()]
    except OSError:
        return []


def save_seen(ids):
    args.seen.parent.mkdir(parents=True, exist_ok=True)
    args.seen.write_text("\n".join(ids[-3000:]) + "\n", encoding="utf-8")


def received(item):
    try:
        return item.ReceivedTime
    except Exception:  # noqa: BLE001
        return None


def main():
    seen = load_seen()
    known = set(seen)

    def remember(entry_id):
        if entry_id not in known:
            known.add(entry_id)
            seen.append(entry_id)

    first_look, last_problem = True, None
    newest_at_start = None  # emails older than this were there before the watcher started
    print("Watching the Outlook inbox. Stop with Ctrl+C.", flush=True)
    while True:
        try:
            window = newest(open_inbox(), LOOK)
            if first_look:
                times = [t for t in (received(item) for item in window) if t is not None]
                newest_at_start = max(times) if times else None
            fresh = []
            for item in window:
                try:
                    entry_id, kind = str(item.EntryID), int(item.Class)
                except Exception:  # noqa: BLE001
                    continue
                if entry_id in known:
                    continue
                if kind not in (MAIL, MEETING_REQUEST):  # read receipts, delivery reports and the like
                    remember(entry_id)
                    continue
                if not first_look:
                    # When you delete or file emails, older ones move up into the newest 50. They are not new.
                    when = received(item)
                    try:
                        old = newest_at_start is not None and when is not None and when < newest_at_start
                    except TypeError:
                        old = False
                    if old:
                        remember(entry_id)
                        continue
                fresh.append((entry_id, item))
            if first_look:  # what is already there counts as seen, apart from --catch-up
                keep = fresh[:args.catch_up] if args.catch_up > 0 else []
                for entry_id, _ in fresh[len(keep):]:
                    remember(entry_id)
                fresh, first_look = keep, False
                print(f"Inbox found. {len(fresh)} earlier email(s) to handle now; then only new ones.", flush=True)
            for entry_id, item in reversed(fresh):  # oldest first
                remember(entry_id)   # before the model runs: an email that makes the script fail must not come back forever
                save_seen(seen)
                handle(item)
            save_seen(seen)
            last_problem = None
        except RuntimeError as err:
            if str(err) != last_problem:
                print(time.strftime("%H:%M:%S"), f"{err} Trying again every {max(5, args.interval)} seconds.", flush=True)
            last_problem = str(err)
        except Exception as err:  # noqa: BLE001  e.g. Outlook is busy or was just closed
            text = f"Outlook did not answer ({type(err).__name__})."
            if text != last_problem:
                print(time.strftime("%H:%M:%S"), text, f"Trying again every {max(5, args.interval)} seconds.", flush=True)
            last_problem = text
        if args.once:
            break
        time.sleep(max(5, args.interval))


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nStopped.")
