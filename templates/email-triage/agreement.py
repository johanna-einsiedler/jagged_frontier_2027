"""Compare the model's labels with your own labels.

Run:   uv run agreement.py
       uv run agreement.py --input data/inbox_mine.csv
"""
import argparse
import csv
from collections import Counter
from pathlib import Path

HERE = Path(__file__).parent
ap = argparse.ArgumentParser()
ap.add_argument("--input", type=Path, default=HERE / "data" / "inbox_synthetic.csv", help="CSV with your labels in the column my_label")
ap.add_argument("--model-labels", type=Path, default=HERE / "output" / "labels_model.csv")
args = ap.parse_args()

with open(args.input, newline="", encoding="utf-8") as f:
    emails = {r["id"]: r for r in csv.DictReader(f)}
with open(args.model_labels, newline="", encoding="utf-8") as f:
    model = {r["id"]: r for r in csv.DictReader(f)}

pairs = [(emails[i], model[i]) for i in model if i in emails and emails[i].get("my_label", "").strip()]
if not pairs:
    raise SystemExit(f"No emails with a label of yours. Fill in the column my_label in {args.input.name} first.")
mine = [e["my_label"].strip() for e, _ in pairs]
theirs = [m["model_label"] for _, m in pairs]
n = len(pairs)
labels = sorted(set(mine) | set(theirs))

agree = sum(a == b for a, b in zip(mine, theirs))
p_o = agree / n
cm, ct = Counter(mine), Counter(theirs)
p_e = sum(cm[l] * ct[l] for l in labels) / n**2          # agreement expected by chance
kappa = (p_o - p_e) / (1 - p_e) if p_e < 1 else float("nan")

print(f"{n} emails with a label from you and from the model\n")
print(f"Agreement:      {agree} of {n} ({p_o:.0%})")
print(f"Cohen's kappa:  {kappa:.2f}   (agreement beyond chance; 1 = perfect, 0 = chance level)")
found = [m["evidence_found"] for _, m in pairs if m["model_label"] != "FAILED"]
if found:
    print(f"Evidence quote really in the email: {found.count('yes')} of {len(found)}")
failed = theirs.count("FAILED")
if failed:
    print(f"No usable answer from the model: {failed}")

print("\nPer category (your label as the reference)")
print(f"  {'category':<20}{'yours':>6}{'model':>7}{'both':>6}{'recall':>8}{'precision':>11}")
for l in labels:
    both = sum(a == b == l for a, b in zip(mine, theirs))
    rec = f"{both / cm[l]:.0%}" if cm[l] else "-"
    pre = f"{both / ct[l]:.0%}" if ct[l] else "-"
    print(f"  {l:<20}{cm[l]:>6}{ct[l]:>7}{both:>6}{rec:>8}{pre:>11}")

print("\nConfusion table (rows: your label, columns: model's label)")
short = [l[:10] for l in labels]
print(" " * 20 + "".join(f"{s:>11}" for s in short))
for a in labels:
    print(f"  {a:<18}" + "".join(f"{sum(x == a and y == b for x, y in zip(mine, theirs)):>11}" for b in labels))

out = args.model_labels.parent / "disagreements.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f)
    w.writerow(["id", "subject", "my_label", "model_label", "evidence_quote", "evidence_found"])
    for e, m in pairs:
        if e["my_label"].strip() != m["model_label"]:
            w.writerow([e["id"], e["subject"], e["my_label"], m["model_label"], m["evidence_quote"], m["evidence_found"]])
print(f"\n{n - agree} disagreement(s) saved to {out}")
print("Read them: is the model wrong, were you inconsistent, or is the codebook unclear?")
