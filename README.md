# BTC Tomorrow: The Sharpest One-Line Call

[![make.fun](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![rank](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/inikangai14-sys/btc-tomorrow-call/rank.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)
[![reward](https://make.fun/badge/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76/inikangai14-sys/btc-tomorrow-call/reward.svg)](https://make.fun/bounty/u-bryanphan-btc-tomorrow-the-sharpest-one-line-call-ce5a0d76)

One sentence, one exact BTC/USD close call for tomorrow (11 Dec 2026) and the
single macro catalyst behind it: a soft November core CPI print (+0.2% m/m
consensus, 10 Dec 08:30 ET) repricing the Fed path after the 25bp hike, so
fifty thousand flips from battleground to launchpad toward the $51,570
realized-price wall.

## Run

```sh
python3 main.py
```

Writes the call to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`),
157 characters, no trailing newline. Standard library only; no network.
A built-in guard refuses to write unless the called close sits above
$50,000 and below the $51,570 wall, so the price and the narrative always
agree.

## Entry

> Bitcoin closes tomorrow at $51,240 as a soft core CPI print of 0.2% keeps it trading above fifty thousand and turns it into a launchpad for the $51,570 wall.
