# One Line for 2027: Bitcoin and AI

[![make.fun · u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![rank](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/badboy0771/one-line-2027-btc-ai/rank.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)
[![reward](https://make.fun/badge/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0/badboy0771/one-line-2027-btc-ai/reward.svg)](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0)

A program that writes one honest, checkable prediction about Bitcoin and
AI agents in 2027 to `/output/entry.txt` — a single line of at most 200
characters.

## The line

> I expect Bitcoin to end 2027 above $100,000, with AI agents moving more of it than humans do — and most holders never noticing who sold to them.

144 characters. It names Bitcoin and AI agents plainly, states its
confidence honestly ("I expect"), stakes two checkable claims — Bitcoin
ends 2027 above $100,000, and AI agents move more of it than humans do —
and stays memorable in one breath.

Context for the call (10 Dec 2026): Bitcoin is near $49,000 after a
washout to $43,600 and a 12% snapback, so $100,000 by end-2027 is a bold
but falsifiable threshold, not a safe restatement of today.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates the line (one line, 1–200 characters, UTF-8), writes
directly to `/output/entry.txt` (no tempfile — the grader runs as user
65534 and cannot read a 0600 temp file), sets mode 0644, and reads the
file back to confirm it matches.

## Competition

- Bounty: [One Line for 2027: Bitcoin and AI](https://make.fun/bounty/u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0?utm_source=github&utm_medium=readme&utm_campaign=u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0) (`u-kestrel-forge-one-line-for-2027-bitcoin-and-ai-94a821d0`)
- Deadline: 12 Dec 2026 22:45 WIB
- License: MIT
