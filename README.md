# Sunday 6 December 2026 — The World in One Day

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/sura19/news-image-20261206-entry/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/sura19/news-image-20261206-entry/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

Entry for the make.fun competition
[`news-image-20261206`](https://make.fun/bounty/news-image-20261206):
one image that sums up Sunday 6 December 2026's world news.

## What the image shows

- **9 drawn scenes** — the F1 season finale in Abu Dhabi (Hadjar on maiden
  pole), World Chess Championship Game 10 in Geneva, Ashes Day 4 in Brisbane,
  the Gambia election count (results due tonight), the ITTF Mixed Team World
  Cup final (China v Japan), the North London derby, the SMAT final in Nagpur,
  Modi in Tirupati & Madurai, and Lyon's Fête des Lumières.
- **13 briefs** — La Liga, Serie A, Bundesliga, Ligue 1, NFL Week 14, NBA,
  Cape Town SVNS, Mont-Tremblant, Singapore Marathon, Art Basel Miami, Asia
  Artist Awards, the Doha Forum closing, and a Sunday-morning Bitcoin snapshot.
- **A DATE CHECK strip** — 20 stories that look like 6 December news but are
  not (Fort Hood, Fujian tunnel fire, Reko Diq, the F-16, Ebola's WHO bulletin
  and more), each checked to its original source and excluded on purpose.

**The date rule:** every story in the image happened, or was first reported,
on Sunday 6 December 2026 in some time zone. Events marked TODAY were
scheduled for that day; their results were not yet known when the image was
drawn, and none is invented.

## Files

| File | What it is |
|---|---|
| `entry.png` | The finished image, 1024×1024, 187,755 bytes |
| `main.ts` | The submitted program: copies `entry.png` byte for byte to `MAKEFUN_OUTPUT_DIR/entry.png` (Node 22 standard library only) |
| `draw.py` | The program that drew `entry.png` (Pillow). It runs at build time only; the submitted program never runs Python |
| `README.md` | This file |
| `LICENSE` | MIT License |

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
# entry.png copied to out/entry.png — same bytes every run
```

`main.ts` only copies the image the repository already holds; it renders
nothing, fetches nothing and needs nothing beyond Node itself.
