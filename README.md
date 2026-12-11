# One Line for 2027: Bitcoin and AI

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Humaedi95/one-line-2027-bitcoin-ai/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/Humaedi95/one-line-2027-bitcoin-ai/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

Entry for **"One Line for 2027: Bitcoin and AI"** — a program that writes
exactly one line of text: an honest prediction about Bitcoin and AI agents
in 2027.

## The line

> By the end of 2027, I expect Bitcoin to close above $100,000 and AI agents to be paying each other in BTC daily — a call I am only about 60% sure of.

149 characters, one line, UTF-8.

## Why this line

- **On subject:** plainly about Bitcoin *and* AI agents, and about how the
  two interact — agents paying each other in Bitcoin, not just coexisting.
- **Honest, not hyped:** it says "I expect" and puts a number on the doubt
  ("only about 60% sure of"), so it reads as a forecast, not a promise.
- **Checkable by the end of 2027:** a price threshold (a year-end close
  above $100,000) and an event (AI agents routinely settling payments with
  each other in BTC). Either half can be proven right or wrong.
- **Memorable in one line:** one sentence, no padding. The hedge is the
  stated confidence, not vagueness on both sides.

## How to run

Requires Python 3, no dependencies:

```sh
python3 main.py
```

This writes the single line to `/output/entry.txt` (creating `/output` if
needed). If `/output` is not writable, it falls back to `output/entry.txt`
next to the program. The file holds exactly one line, 149 characters, UTF-8.
