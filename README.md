# Grounded or not?

A small checker that takes a reference document and an AI answer, and gives a
verdict for each claim (sentence) in the answer: **supported**, **partial**, or
**unsupported** — with the reason shown.

## Run it (one command)

```bash
python3 checker.py examples/reference.txt examples/supported.txt
python3 checker.py examples/reference.txt examples/unsupported.txt
python3 checker.py examples/reference.txt examples/partial.txt
python3 test_checker.py
```

## How it works

Deterministic, no paid API. For each claim it extracts content words and
numbers, then scores overlap with the reference. A number in the claim that
does not appear in the reference (e.g. "90 days" when the policy says 30) is
flagged unsupported immediately. Word overlap >= 75% is supported, 45-75% is
partial, below that unsupported.

## How I tested it

Three hand-written cases against a refund-policy reference: a fully supported
answer, a fully unsupported one (wrong window, invented warranty), and an
in-between one (correct window, invented gift card). `test_checker.py` runs
all three and asserts the verdicts. All tests pass.

## Where it breaks

- Paraphrases with synonyms score low even when true ("money back" vs "refund").
- Negation: "sale items can be refunded" overlaps heavily with "sale items
  cannot be refunded" and would wrongly pass.
- It checks presence, not meaning: a claim can reuse reference words in a
  wrong relationship and still score as supported.

## What I would change with more time

Add an embedding-based similarity check as a second signal for paraphrases,
and explicit negation detection, then compare both signals on a larger
labelled set before trusting either alone.
