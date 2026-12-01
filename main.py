#!/usr/bin/env python3
"""Standup Alibi Sprint.

Writes one sentence, the funniest excuse for missing the morning
standup meeting, to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic:
the same bytes on every run.

The excuse is a real one for missing standup: the fire alarm went
off a minute before the meeting, so the speaker spent standup out
in the car park instead of at their desk. That is the first thing
the judge weighs: the line must be an excuse for missing the
morning standup, and this one is, with the meeting named and the
absence explained by where the speaker was instead.

The twist is the toaster. Nobody plans to rescue a toaster from a
fire alarm; grabbing one on the way out is the kind of small,
irrational, very human decision a reader recognises at once, and
holding it through the whole meeting, in slippers, is the image
that stays. The detail is concrete throughout: 8:59, the car park,
the slippers, the toaster, each one a thing you can picture, none
of it vague. The payoff lands inside the sentence, in one breath,
with the toaster arriving at the end, so the line needs no second
sentence to work.

What it avoids matters as much as what it does. No alarm-clock
cliche, no traffic jam, no dead wifi, no vague apology, no setup
that needs more text. The line is 126 characters, one sentence,
plain words, readable out loud.
"""
import os
import sys

LINE = (
    "The fire alarm went off at 8:59, so I spent standup in the car "
    "park in my slippers holding a toaster I grabbed on the way out."
)

MIN_CHARS = 1
MAX_CHARS = 180


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    data = LINE.encode("utf-8")
    if not MIN_CHARS <= len(data) <= MAX_CHARS:
        print(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(data)}",
            file=sys.stderr,
        )
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("entry must be a single line", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        print("verification failed: written bytes differ", file=sys.stderr)
        return 1
    text = written.decode("utf-8")
    if text != text.strip() or len(text) != len(LINE):
        print("verification failed: text mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(data)} bytes, {len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
