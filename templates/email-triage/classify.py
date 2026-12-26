"""Sort emails into the categories of codebook.md with a model on this computer.

Run:   uv run classify.py                          (the synthetic inbox)
       uv run classify.py --input data/inbox_mine.csv
       uv run classify.py --limit 5                (a quick test)

The emails never leave the computer: the script only talks to localhost.
"""
import argparse
import csv
import re
from pathlib import Path

from local_model import LocalModel, parse_json

HERE = Path(__file__).parent
ap = argparse.ArgumentParser()
ap.add_argument("--input", type=Path, default=HERE / "data" / "inbox_synthetic.csv")
ap.add_argument("--output", type=Path, default=HERE / "output" / "labels_model.csv")
ap.add_argument("--codebook", type=Path, default=HERE / "codebook.md")
ap.add_argument("--model", help="model name; default: the installed model with 'apertus' in its name")
ap.add_argument("--base-url", help="server address if not the Ollama or LM Studio default")
ap.add_argument("--limit", type=int, help="only the first N emails")
args = ap.parse_args()

codebook = args.codebook.read_text()
labels = re.findall(r"^- \*\*([a-z_]+)\*\*:", codebook, flags=re.M)  # the categories listed in the codebook
if len(labels) < 2:
    raise SystemExit("Found no categories in the codebook. Each needs a line like:  - **name**: what it means")
schema = {
    "type": "object",
    "properties": {
        "label": {"type": "string", "enum": labels},
        "evidence_quote": {"type": "string"},
        "due_date": {"type": ["string", "null"]},
    },
    "required": ["label", "evidence_quote", "due_date"],
    "additionalProperties": False,
}
system = (codebook + "\n\nAnswer with one JSON object with exactly these keys: "
          '"label", "evidence_quote", "due_date". No other text.')


def squash(text):
    return re.sub(r"\s+", " ", text).strip().lower()


with open(args.input, newline="", encoding="utf-8") as f:
    emails = list(csv.DictReader(f))
if args.limit:
    emails = emails[:args.limit]

model = LocalModel(model=args.model, base_url=args.base_url)
print(f"Categories: {', '.join(labels)}\n{len(emails)} emails from {args.input.name}\n")

rows = []
for e in emails:
    body = e["body"][:3000]
    user = (f"From: {e['sender_name']} <{e['sender_email']}>\nDate: {e['date']}\n"
            f"Subject: {e['subject']}\n\n{body}")
    row = {"id": e["id"], "model_label": "", "evidence_quote": "", "evidence_found": "",
           "due_date": "", "seconds": ""}
    for attempt in (1, 2):  # one retry if the answer is not usable
        try:
            raw, info = model.chat(system, user, schema=schema, num_ctx=8192, max_tokens=300, seed=attempt)
            answer = parse_json(raw)
            if answer.get("label") not in labels:
                raise ValueError(f"unknown label {answer.get('label')!r}")
            quote = str(answer.get("evidence_quote") or "")
            row.update(model_label=answer["label"], evidence_quote=quote,
                       # does the quoted evidence really appear in the email?
                       evidence_found="yes" if quote and squash(quote) in squash(e["subject"] + " " + body) else "no",
                       due_date=answer.get("due_date") or "", seconds=info["seconds"])
            break
        except Exception as err:  # noqa: BLE001
            row["model_label"] = "FAILED"
            row["evidence_quote"] = f"{type(err).__name__}: {err}"[:200]
    rows.append(row)
    print(f"{e['id']:>4}  {row['model_label']:<18} {e['subject'][:60]}")

args.output.parent.mkdir(parents=True, exist_ok=True)
with open(args.output, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(f"\nSaved {args.output}\nNext: uv run agreement.py" + (f" --input {args.input}" if "synthetic" not in args.input.name else ""))
