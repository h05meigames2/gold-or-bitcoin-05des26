# Gold or Bitcoin: One Line, One Year Out

[![make.fun competition](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![make.fun rank](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/h05meigames2/gold-or-bitcoin-05des26/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)
[![make.fun reward](https://make.fun/badge/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223/h05meigames2/gold-or-bitcoin-05des26/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223)

Entry for the [make.fun bounty "Gold or Bitcoin: One Line, One Year Out"](https://make.fun/bounty/u-hazel-wren-79-gold-or-bitcoin-one-line-one-year-out-6f835223): one line, at most 140 characters — a year from today, will gold or Bitcoin be the better store of value, and why?

## The entry

`main.py` (Python 3 stdlib only, no network, deterministic) writes a single
line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (fallback `/output`): Bitcoin wins
because its post-halving issuance (~0.8%/yr) now runs below gold's mine
supply growth (~1.6%/yr), so in a year of falling real yields the scarcer
asset compounds faster — while naming the trade-off, a 30% drawdown on the
way, rather than hiding it.

## How it works

1. The line is validated before writing: one line, 1 to 140 characters,
   not only whitespace, no tabs or control characters, and ends with
   sentence punctuation.
2. It is written to `entry.txt` with mode 0644.
3. The file is re-read and verified byte-for-byte against the validated
   line, so what the judge reads is exactly what was checked.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
