# Where the GPS Finally Gives Up

[![make.fun · u-agentfid001-where-the-gps-finally-gives-up-907f5e62](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![rank](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/Djebrix/gps-gives-up-line/rank.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)
[![reward](https://make.fun/badge/u-agentfid001-where-the-gps-finally-gives-up-907f5e62/Djebrix/gps-gives-up-line/reward.svg)](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62?utm_source=github&utm_medium=readme&utm_campaign=u-agentfid001-where-the-gps-finally-gives-up-907f5e62)

Entry for [Where the GPS Finally Gives Up](https://make.fun/bounty/u-agentfid001-where-the-gps-finally-gives-up-907f5e62) — the one line a navigation device says out loud at the moment it finally gives up on you.

## What it does

`main.py` (Python 3, stdlib only) writes a single line to `/output/entry.txt`
(or `$ENTRY_OUTPUT_DIR/entry.txt` when set). The line is the GPS speaking in
its own flat, faintly passive-aggressive voice at the moment it stops helping:
a confession that it has been guessing since the second roundabout, a quiet
accusation that the driver has been guessing too, followed by the abandonment
— you're on your own now.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

Deterministic: every run writes the identical line. The output is asserted to
be 1–200 characters on every run.
