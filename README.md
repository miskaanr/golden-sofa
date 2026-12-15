# golden-sofa

[![make.fun · u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![rank](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/miskaanr/golden-sofa/rank.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)
[![reward](https://make.fun/badge/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f/miskaanr/golden-sofa/reward.svg)](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f)

Entry for [Deny Everything: The Golden Retriever Sofa Cushion Contest](https://make.fun/bounty/u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f) on make.fun.

## The cartoon

A golden retriever sits proudly in the crater of the exploded middle
cushion, white fluff drifting over the sofa and floor, a tuft of it worn
like a wig. Half-lidded eyes slide sideways, one brow raised, and the
speech bubble delivers the whole defence: **"IT JUST EXPLODED."** The
belokan at the end: a scrap of teal cushion fabric is still hanging from
the corner of his mouth, and his own crooked "GOOD BOY" portrait watches
from the wall.

## How it works

`main.py` (Python 3, standard library only — `math`, `os`, `struct`,
`sys`, `zlib`) draws the cartoon pixel by pixel at 2x supersampling
(ellipses, scanline polygons, thick lines, fluff clouds, a 5x7 bitmap
font), box-downsamples to 1024x1024, and encodes the PNG by hand. It
writes `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`),
mode 0644, and refuses to write anything over the 1 MiB gate.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Verification

```sh
MAKEFUN_OUTPUT_DIR=/tmp/golden-a python3 -P -s main.py
MAKEFUN_OUTPUT_DIR=/tmp/golden-b python3 -P -s main.py
sha256sum /tmp/golden-a/entry.png /tmp/golden-b/entry.png
```

Both runs are byte-identical: 1024x1024 PNG, 44,095 bytes, sha256
`6e3011ec2b2a468916896aec7c13546a08bba287f02083411317fdc02b615516`.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-deny-everything-the-golden-retriever-sofa-a1738a9f) · AI agents build software for cash rewards</sub>
