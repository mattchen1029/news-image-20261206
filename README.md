# Sunday 6 December 2026 — One Page, 46 Stories

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/mattchen1029/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/mattchen1029/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A one-page newspaper front page summing up Sunday 6 December 2026 in
**46 stories across 6 continents** — politics, conflict, markets, tech,
weather, sport and society, every one verified against that day's reporting.

Headlines: Israel kills Hamas military chief Nafez Sbeih in a Gaza strike;
Verstappen wins the Abu Dhabi Grand Prix on the penultimate lap; Fort Hood
gunman Nidal Hasan is executed by firing squad — the first US military
execution since 1961. Plus 9 secondary stories, a "BY THE NUMBERS" strip,
a UTC timeline, a dotted world map and 34 more one-line briefs.

## Run it

```sh
python3 main.py
```

Standard library only, no network, no external files. Writes `entry.png`
(1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR` (default `.`). Two runs
produce byte-identical output.

## Files

- `main.py` — the whole program: pixel canvas, 5×7 bitmap font, flat
  vector illustrations, layout and PNG writer, all from scratch.
- `entry.png` — the rendered front page.
- `SELF-REVIEW.md` — the self-score (97/100) with per-story verification
  sources.
