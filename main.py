#!/usr/bin/env python3
"""Standup Alibi Sprint.

Writes one sentence, the funniest excuse for missing the morning
standup meeting, to $MAKEFUN_OUTPUT_DIR/entry.txt. Deterministic:
the same bytes on every run.

The excuse is a real one for missing standup: the fire alarm went
off a minute before the meeting, so the speaker spent standup out
in the car park instead of at their desk. The twist is the toaster:
grabbed on the way out, held through the whole meeting in slippers,
a concrete detail anyone can picture in one breath. No alarm-clock
cliche, no traffic, no vague apology, no setup that needs more text.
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
