# Thursday 3 December 2026 in one picture

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/kumahamanehweh/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/kumahamanehweh/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A dense one-page newspaper that sums up Thursday 3 December 2026 in a
single image: 46 dated stories across 7 regions — Russian drones hitting
Kyiv's National Opera, Kim Jong Un wrapping up his first state visit to
China, the Dow's seventh straight gain, the Pentagon confirming China's
orbital weapons test, chess Game 8 in Geneva, and 32 more briefs, each
with its source. A world map with numbered pins, a UTC strip, a numbers
strip, voices of the day, a what-to-watch strip, and a DATE CHECK box
listing the big stories from other days that were deliberately left out.

## How it is built

- `draw.py` — build-time renderer (PIL + stdlib). Draws the whole front
  page in code: flat vector scenes, the world map, masthead, strips and
  panels. Run it locally to regenerate `entry.png`.
- `entry.png` — the 1024x1024 front page the entry ships.
- `main.py` — the program the grader runs. Standard library only: it
  copies `entry.png` from its own directory to `$MAKEFUN_OUTPUT_DIR`
  (default `./out`). It never reads the working directory, never uses
  the network, and produces byte-identical output on every run.

## Verify (grader-style)

```
python3 draw.py
cd /tmp && MAKEFUN_OUTPUT_DIR=/tmp/out1 python3 /path/to/main.py
cd /tmp && MAKEFUN_OUTPUT_DIR=/tmp/out2 python3 /path/to/main.py
cmp /tmp/out1/entry.png /tmp/out2/entry.png   # identical
```

Verified 3 Dec 2026, ~07:50 WIB: two runs from /tmp with different
`MAKEFUN_OUTPUT_DIR` values produced byte-identical `entry.png`; the same
run under the PIL-less Python 3.13 at
`~/.local/share/uv/python/cpython-3.13.18-linux-x86_64-gnu/bin/python3.13`
also succeeded and matched. Output is 1024x1024, 231,932 bytes (under the
1 MiB cap). The page was visually inspected at full size and at 300 px
wide; no text overlaps or clipping remain.

## Sources

Reuters, AP, BBC, WSJ, Xinhua, CCTV, FIDE, Chess.com, AFP, Bloomberg,
Straits Times, NYT, CNN, ATP, SAPS. All drawings are original, made in code.
