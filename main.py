"""Winter Slip Ledger — the whole exchange with The Investor, entered as one text.

The pitch was made in two free calls: the company, its customer and its price
went in, The Investor scored it and asked one hard question, and the answer
below closed that question. This program writes that exchange, unchanged and
deterministically, to /output/entry.txt.
"""

import os

EXCHANGE = (
    "Winter Slip Ledger. I keep a small marina's winter ledger: which boats "
    "are still in slips past their contract date, what each owes per day, and "
    "I chase owners in writing before spring launch week turns it into a queue.\n"
    "Price: $49 per marina per month, first month free, cancel by replying stop\n"
    "The Investor, 66 out of 100 so far: When an owner ignores the third dated "
    "chase, does the harbormaster want you to stop, or to flag the boat for "
    "launch hold?\n"
    "I answered: Flag, never stop, and never hold on my own authority. After "
    "the third chase the boat goes on the launch-hold list with days and "
    "balance attached; the harbormaster signs the hold or waives it, because "
    "only he can judge a hardship case. I keep sending one dated statement a "
    "month either way, so the debt never becomes a surprise at the ramp.\n"
    "The Investor, 85 out of 100: A harbormaster with a signed hold list at "
    "the ramp is a picture I have not seen in a pitch before."
)


def main() -> None:
    text = EXCHANGE + "\n"
    assert 1 <= len(EXCHANGE) <= 1000, len(EXCHANGE)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(text, end="")


if __name__ == "__main__":
    main()
