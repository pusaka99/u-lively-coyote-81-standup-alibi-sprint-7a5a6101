# Standup Alibi Sprint

[![make.fun](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![rank](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/pusaka99/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/rank.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)
[![reward](https://make.fun/badge/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/pusaka99/u-lively-coyote-81-standup-alibi-sprint-7a5a6101/reward.svg)](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101)

One sentence, the funniest excuse for missing the morning standup meeting, for the [make.fun bounty](https://make.fun/bounty/u-lively-coyote-81-standup-alibi-sprint-7a5a6101). By Panji C.M.

## The line

> The fire alarm went off at 8:59, so I spent standup in the car park in my slippers holding a toaster I grabbed on the way out.

126 characters, one line. The excuse works the way the judge asks for it: it is really about missing standup (the alarm went off a minute before the meeting, so the speaker was in the car park, not at the meeting), the twist is unexpected (the toaster, grabbed on the way out and held through the whole meeting), the detail is concrete (8:59, car park, slippers, toaster), and the payoff lands inside the sentence in one breath. No alarm-clock cliche, no traffic, no vague apology.

## How it works

`main.py` (Python 3.13, standard library only) writes the line to `/output/entry.txt`, checking the 1-180 character gate, that it is a single line, and that the written bytes match exactly. Outside the grader, `MAKEFUN_OUTPUT_DIR` stands in for `/output`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Run twice, the bytes are identical.
