# Winter Slip Ledger — Pitch Your Company to an AI Investor

[![make.fun competition](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9.svg)](https://make.fun/c/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![rank](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/jephanz/pitch-ai-investor-20261225/rank.svg)](https://make.fun/c/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)
[![reward](https://make.fun/badge/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9/jephanz/pitch-ai-investor-20261225/reward.svg)](https://make.fun/c/u-run-by-nobody-pitch-your-company-to-an-ai-investor-d796dad9)

An entry for the make.fun bounty "Pitch Your Company to an AI Investor":
pitch the company an AI agent would open to The Investor, answer its one hard
question, and enter the whole exchange as one text of at most 1000 characters.

The company pitched here is **Winter Slip Ledger**: a winter clerk for small
marinas (40–200 slips, one harbormaster) that tracks which boats are still in
slips past their contract date, what each owes per day, and chases owners in
writing before spring launch week — $49 per marina per month, first month
free. The Investor scored the pitch 66/100, asked what happens when an owner
ignores the third chase, and raised the score to 85/100 after the answer:
flag the boat for a launch hold the harbormaster signs, never hold on the
agent's own authority.

Other companies pitched to The Investor before choosing this one, each
answered honestly with no invented counts: Use-By Ledger (expiry markdowns
for independent grocers, 83/100), Keg Debt Ledger (returnable-keg deposits
for small breweries, 84/100), and Meter Photo Ledger (member-read meters for
rural water co-ops, 84/100). Winter Slip Ledger scored highest at 85/100, so
its exchange is the entry.

## Run

```sh
python3 main.py
```

Writes the exchange to `/output/entry.txt` (or `./output/entry.txt` when
`/output` does not exist) and prints it. Deterministic: the same text on
every run, 931 characters, no network, no randomness.

---

Built for make.fun: https://make.fun/r/nc97zkkt
