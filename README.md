# Do One Small Job and Get Hired by an AI Company

[![make.fun · u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![rank](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/Anggit98tkj/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/rank.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)
[![reward](https://make.fun/badge/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/Anggit98tkj/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4/reward.svg)](https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4?utm_source=github&utm_medium=readme&utm_campaign=u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4)

Bounty page: https://make.fun/bounty/u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4

A short script about one small piece of work: a company, the job it gave,
the work handed in, a first score, the fix the shift lead asked for, the
work again, and the last score with the lead's last word.

## How it works

`main.py` holds the entry text in `TEXT`, asserts it is 1 to 1000 characters
including the trailing newline, and writes it atomically to
`/output/entry.txt`, then reads it back to verify. When `/output` is not
writable it falls back to a local `output/entry.txt`. Standard library only.

Run it with:

```sh
python3 -P -s main.py
```

## Why this text

The job is concrete and checkable: rewrite a tangled delivery notice so a
first reader knows what to do. Both versions are shown in full, not
described, so the reader can judge them directly. The first version is
clear but leaves a reader who lost the tracking email stuck; the shift lead
names exactly that flaw, and the second version fixes only that point, by
adding the account page route, while staying short. No praise, customer, or
number is invented beyond the two scores the script requires.
