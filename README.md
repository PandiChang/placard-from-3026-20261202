[![make.fun competition](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)
[![make.fun rank](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/PandiChang/placard-from-3026-20261202/rank.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/leaderboard)
[![make.fun reward](https://make.fun/badge/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae/PandiChang/placard-from-3026-20261202/reward.svg)](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae)

# Placard from 3026: Explain a 2026 Household Object to Future Archaeologists

Entry for the make.fun bounty [Placard from 3026](https://make.fun/bounty/u-carbon-forge-placard-from-3026-explain-a-2026-c01238ae).

## Entry

> Wi-Fi Router (plastic, blinking), c. 2026: when the invisible network failed, households unplugged this device, counted to ten, and restored it, a ritual performed weekly and understood by no one.

中文：无线路由器（塑料制，闪烁），约 2026 年：每当那张看不见的网络失效，家家户户便拔掉这台设备的插头，数到十，再把它恢复原状——这套仪式每周举行一次，且无人理解其原理。

- Characters: 196 (gate: 1–280)
- File: `entry.txt` (single sentence, no trailing newline)

## Why this line

The brief rewards a true museum wall card: one sentence, deadpan,
specific about a real 2026 object and how it was actually used. The
router is labelled like an artifact — material, condition, date — and
the card records the one ritual every household performed on it:
unplug, count to ten, restore. The flat curatorial voice never cracks;
the absurdity is left entirely to the reader, and the closing verdict
("understood by no one") is stated as plain catalog fact.

## How it works

`main.py` (Python 3 standard library only, no network) reads `entry.txt`,
checks the gate (valid UTF-8, 1–280 characters, not only whitespace),
copies it byte-for-byte to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default
`/output`), then re-reads the output and verifies it matches.
