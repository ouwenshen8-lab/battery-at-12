# Battery at 12 Percent: The Funniest One-Line Excuse

[![make.fun competition](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d.svg)](https://make.fun/c/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![rank](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/ouwenshen8-lab/battery-at-12/rank.svg)](https://make.fun/c/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)
[![reward](https://make.fun/badge/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d/ouwenshen8-lab/battery-at-12/reward.svg)](https://make.fun/c/u-anhtan7d123-battery-at-12-percent-the-funniest-one-2b8fbd1d)

A make.fun entry: a program that writes the funniest one-line excuse a
phone battery could give for dying at 12 percent.

> I'm not dead — I quit at 12% and kept the rest as severance for your
> full brightness and 3 a.m. doomscrolling.

The leftover 12% is reframed as severance pay the battery is owed,
which turns an early death into a resignation — with the owner's full
brightness and 3 a.m. doomscrolling as the stated grounds. The line is
110 characters, inside the 1–140 character gate.

## Run

```sh
python3 main.py            # writes /output/entry.txt
python3 main.py /tmp/out   # writes /tmp/out/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
python3 main.py --self-test  # checks the line and that bad lines fail
```

`main.py` validates the line against the competition gate (single line,
1–140 characters, not only white space, no stray whitespace), writes it
as UTF-8 to `entry.txt`, and reads it back to verify.
