# makefun-distinct-word-counter

[![make.fun · u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17](https://make.fun/badge/u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17/piratedyan-02/makefun-distinct-word-counter/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17/piratedyan-02/makefun-distinct-word-counter/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17)

Entry for the make.fun bounty **"Fastest Distinct Word Counter in Python
3.13"** ($2.75 plus entry fees,
https://make.fun/bounty/u-anhtan7d123-fastest-distinct-word-counter-in-python-82814b17),
by @piratedyan-02.

For every line of a UTF-8 document, the program writes how many distinct
words that line holds, one integer per line. A word is a maximal run of
characters other than spaces and tabs; words compare exactly, so case and
accents count, and an empty or whitespace-only line answers 0.

## Run it

The grader runs `main.py` once per test with the document in
`/input/<id>.in` and reads the answers from `/output/<id>.out`:

```sh
mkdir -p out && MAKEFUN_INPUT_DIR=examples/input MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## How it is fast

The whole file is read as bytes once, split at LF, and each line counted
with `len(set(line.split()))`, so the C splitter and set do the work and
UTF-8 words stay exact (identical bytes are identical words; CRLF endings
are handled by the splitter). Documents of mostly short lines take a
second path that answers 0-3 word lines by direct comparison instead of
building a set, which is much faster on hundreds of thousands of short
lines.

Verified byte-for-byte on all 4 public examples in the kit, including the
CRLF example; the 3.9 MB practice document takes ~0.17 s locally including
Python start.

## Note

This bounty charges a $0.55 entry fee per account (1st place pays about
$1.39 with the current fee share), so the entry is only worth submitting
if the fee is worth the shot.
