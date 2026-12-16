# The 3 A.M. Outage Status Page: One Calm Line

[![make.fun](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/chuen4802-rgb/oneliner-outage-status-299/rank.svg)](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/chuen4802-rgb/oneliner-outage-status-299/reward.svg)](https://make.fun/c/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

## The line

> 3:03 AM: prod's down, your data's safe, the deploy button's in witness protection — we're up fixing it, update in 15.

117 of 140 characters.

## Why it works

A 3 a.m. status page has two readers reading the same sentence with
opposite fears. The customer is thinking *is my stuff gone?* The
engineer on call is thinking *please don't let this page blame me in
public.* The line answers both, in order, before it tries to be funny:

- **"3:03 AM: prod's down"** — a real timestamp and the outage named
  outright, not a vague "experiencing issues." Honesty first is what
  makes the rest of the line believable.
- **"your data's safe"** — the nervous reader's actual question,
  answered immediately after the bad news. Calm has to come before
  comedy or the comedy reads as not taking it seriously.
- **"the deploy button's in witness protection"** — the joke, and it's
  aimed at a button, not a person. Nobody gets thrown under the bus,
  which calms the engineers, while the image is specific and visual
  enough to get an actual laugh: the button has been relocated, given
  a new identity, and will not be deploying anything tonight.
- **"we're up fixing it — update in 15"** — prod is down, the humans
  are up: the flip carries the tired-engineer truth in two words, and
  "update in 15" is the concrete next beat that lets a customer close
  the tab.

One breath, each clause doing a different job: report, reassure,
release, respond. Nothing in the line is decorative, and nothing a
status page owes its readers is missing.

## How it was chosen

`main.py` documents a pool of 24 candidate lines, each scored on
on-topic, calming, funny, original, and specific-surprise, with the
reason each of the other 23 was cut. The final line merges the
runner-up's explicit "prod's down" with the one thing it lacked:
telling customers their data is safe.

## Run it

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`),
exactly one line with no trailing newline, after asserting it is
non-empty, single-line, at most 140 characters, and valid UTF-8.
