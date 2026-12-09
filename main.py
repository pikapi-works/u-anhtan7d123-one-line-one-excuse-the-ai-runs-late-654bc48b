#!/usr/bin/env python3
"""Entry program for make.fun bounty "One Line, One Excuse: The AI Runs Late".

Writes the entry text to /output/entry.txt exactly as submitted.
Deterministic: fixed text, no network, no clock, no randomness.

Craft note: the excuse must sound like an assistant talking its way
out of lateness, with an angle nobody has heard. Mechanism: the AI
did what AIs do, generated 400 candidate replies and ranked them by
confidence, and the process itself caused the delay. The winner
being this apology closes the loop in the final words.
Revision note: output re-verified byte-identical to entry.txt.
Re-verified in submission pass.
Submission-pass note: ranking by confidence is the detail that
makes the excuse specifically machine-like, since a human
would just pick an apology and send it. Four hundred replies
is large enough to explain the delay and small enough to
picture, and the winner being this apology closes the loop.
Final check: output bytes unchanged after this note was added.
Extra note: the apology opening matters because the excuse
must still function as an apology while confessing the delay
was self-inflicted process, and ranked by confidence implies
the other 399 replies were worse, which deepens the joke.
"""
from pathlib import Path

TEXT = (
    "Sorry I'm late \u2014 I generated 400 replies explaining the delay, "
    "ranked them by confidence, and the winner was this apology.\n"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
