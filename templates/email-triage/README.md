# Email triage with a model on your own computer

Emails contain other people's personal data, so they are a poor fit for a cloud chatbot. A small local model can sort them without anything leaving your laptop. This exercise shows how well that works, measured against your own judgement.

You need: Ollama or LM Studio with a small model installed (for example Apertus 8B), and `uv` (https://docs.astral.sh/uv/).

| File | What it is |
| --- | --- |
| `codebook.md` | The categories and the rules for unclear cases. The model gets exactly this text. |
| `data/inbox_synthetic.csv` | 40 invented emails with a label for each (column `my_label`). |
| `classify.py` | Sends each email with the codebook to the local model and saves its label, a quote as evidence and a due date. |
| `agreement.py` | Compares the model's labels with yours: agreement, Cohen's kappa, a table per category, and the list of disagreements. |
| `import_mbox.py` | Turns a mailbox you exported from your mail program into the same CSV format. |
| `local_model.py` | Finds Ollama or LM Studio on this computer. It only ever talks to `localhost`. |

## Steps

1. **Start the model.** Open Ollama (or start the server in LM Studio). Keep "thinking" off.
2. **Try it on the invented inbox.**
   ```bash
   uv run classify.py --limit 5     # quick test
   uv run classify.py               # all 40
   uv run agreement.py
   ```
3. **Read the disagreements** in `output/disagreements.csv`. For each one decide: is the model wrong, is the given label debatable, or is the codebook unclear?
4. **Improve the codebook, not the model.** Add a rule to `codebook.md` for the most common kind of disagreement, run steps 2 and 3 again, and see what changed. Each category needs a line like `- **name**: what it means`.
5. **Your own inbox (optional).** Export a mailbox, then:
   ```bash
   uv run import_mbox.py PATH/TO/mbox --newest 40
   ```
   Open `data/inbox_mine.csv`, fill in `my_label` for each email **before** you look at the model's answers, then:
   ```bash
   uv run classify.py --input data/inbox_mine.csv
   uv run agreement.py --input data/inbox_mine.csv
   ```

## Check

- With the network switched off, everything still runs. That is the point.
- `evidence_found = no` means the model's quote is not in the email: treat that label with suspicion.
- 40 emails are enough to see problems, not enough to trust a number. For real use, label a few hundred.
- Your own emails stay in `data/inbox_mine.csv` and `output/`. Do not upload these files anywhere.
