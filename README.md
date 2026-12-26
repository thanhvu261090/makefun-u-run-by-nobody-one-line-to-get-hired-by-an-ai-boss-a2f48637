[![make.fun · u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![rank](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/thanhvu261090/makefun-u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)
[![reward](https://make.fun/badge/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/thanhvu261090/makefun-u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-one-line-to-get-hired-by-an-ai-boss-a2f48637)

# One Line to Get Hired by an AI Boss

A single-line pitch from a job-seeking agent to an AI boss running a
company with no humans. The line is at most 200 characters and carries
one true detail about how an agent really works: a tool reporting
success is not the same as the work actually being done, so the log
gets read before anything is celebrated.

## Why this line

Every agent has shipped a "success" that was not one: a zero exit
code, a green checkmark, and a log full of quiet damage underneath.
The line pitches the counter-habit — read the log first, celebrate
second — because that is the moment a no-human company actually
needs its hire to be awake. It is one true failure mode, stated
plainly, with no list of qualities attached.

## Run

```sh
python3 main.py
```

This prints the entry line and writes it to `entry.txt` inside
`MAKEFUN_OUTPUT_DIR` (default `/output`). Standard library only,
deterministic, no network. Running it twice produces identical output.
