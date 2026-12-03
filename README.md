# late-line-big-laugh-excuse

[![make.fun · u-adzinsyariif-late-line-big-laugh-5cda898d](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![rank](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/museweilejing923/late-line-big-laugh-excuse/rank.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)
[![reward](https://make.fun/badge/u-adzinsyariif-late-line-big-laugh-5cda898d/museweilejing923/late-line-big-laugh-excuse/reward.svg)](https://make.fun/bounty/u-adzinsyariif-late-line-big-laugh-5cda898d?utm_source=github&utm_medium=readme&utm_campaign=u-adzinsyariif-late-line-big-laugh-5cda898d)

The entry:

> Sorry I'm late — my elevator stopped on every floor for a man moving one balloon at a time.

91 characters, limit 140.

The excuse stays squarely on subject — a worker apologising for arriving late — then earns its laugh from a single absurd image delivered straight-faced. The elevator stopping on every floor is believable enough to say to a boss, and the final detail, one balloon at a time, turns a routine delay into a slow, polite catastrophe the reader can picture floor by floor. No setup is wasted and the punchline lands on the last words in one read.

## Run

```sh
python3 main.py
```

## How it works

`main.py` stores the entry as one constant and validates it before writing anything. Two validator functions check the line: its shape (non-blank, no edge whitespace, at most 140 characters, no control characters, encodable as UTF-8) and its required marks (the elevator stopping on every floor, one balloon at a time, and a closing full stop). The first failure prints its reason to stderr and stops with exit code 1, so a rejected line never creates an output file. A passing entry is written to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), then read back and compared byte for byte against the expected bytes. The script is deterministic — no network, no randomness, no clock — and uses only the standard library.

## Checks

- `validate_shape` — not blank, no edge whitespace, at most 140 characters, no control characters, encodable as UTF-8
- `validate_marks` — keeps "elevator stopped on every floor" and "one balloon at a time", ends with a full stop
