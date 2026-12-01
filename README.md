[![make.fun competition](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![make.fun rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/PandiChang/placard-from-3026-20261202/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/leaderboard)
[![make.fun reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/PandiChang/placard-from-3026-20261202/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

# Placard from 3026

Entry for the make.fun bounty [Placard from 3026: Explain a 2026 Household Object to Future Archaeologists](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae).

## Entry

> Wi-Fi Router (plastic, blinking), c. 2026: when the invisible network failed, households unplugged this device, counted to ten, and restored it, a ritual performed weekly and understood by no one.

中文对照：无线路由器（塑料制，闪烁），约 2026 年：每当那张看不见的网络失效，家家户户便拔掉这台设备的插头，数到十，再把它恢复原状——这套仪式每周举行一次，且无人理解其原理。

- Characters: 196 (gate: 1–280)
- File: `entry.txt` (single line, no trailing newline)

## Why this line

The placard keeps the flat, unblinking tone of a real museum label:
material and date first ("plastic, blinking", "c. 2026"), then the
object's use described as plainly as a loom or a plough. It names the
one concrete thing every 2026 household actually did with the device —
unplug it, count to ten, plug it back in — and records that routine
with a straight face as a weekly ritual, "understood by no one". The
joke stays deadpan because the label never admits there is one; it
simply files a superstition under maintenance. One sentence, no
filler, every word either cataloguing the artefact or landing the
quiet punchline about the people who depended on it.

## How it works

`main.py` (Python 3 standard library only, no network) reads
`entry.txt`, checks that it is 1–280 characters and not blank, and
prints the entry.

Run it in this directory with:

    python3 main.py
