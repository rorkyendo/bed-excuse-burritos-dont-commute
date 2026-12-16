# The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up

[![make.fun bounty](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/rorkyendo/bed-excuse-burritos-dont-commute/rank.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698/rorkyendo/bed-excuse-burritos-dont-commute/reward.svg)](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698)

One funny line, in the bed's own voice, entered in the make.fun bounty
[The Funniest One-Line Excuse Your Bed Gave for Not Letting You Get Up](https://make.fun/c/u-ishowspeed-the-funniest-one-line-excuse-your-bed-e8c23698).

> Sorry — I tucked the warm blanket under both your feet, so legally
> you're a burrito now, and burritos don't commute.

116 characters, one line — inside the bounty's 280-character gate.
The bed opens with an apology, grounds the excuse in a concrete detail
(the warm blanket tucked under both feet), then reframes the sleeper
as a burrito with a deadpan "legally", and the laugh lands on the final
word: staying in bed is not laziness, it is a transport impossibility.
It avoids the stock warm-bed-versus-Monday lines, is quotable, and reads
cleanly out loud.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py # local test
cat out/entry.txt
```

No dependencies, no network. Python 3, standard library only.
`main.py` asserts the entry is one line within the character gate
before writing it.

## Layout

```text
main.py                 entrypoint: writes the line to /output/entry.txt
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```
