[![news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/mattchen1029/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/mattchen1029/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# Sunday 6 December 2026 — The Day in World News

A one-page newspaper front page summing up Sunday 6 December 2026 in 46 stories across 6 continents: Israel says it killed Hamas's military chief in Gaza, a drone strikes Riyadh's Faisaliah Tower, and the US military carries out its first execution in 65 years lead the page, with nine secondary stories, a By the Numbers strip, a dotted world map with numbered pins, a UTC timeline, and 34 one-line briefs. Every story on the page happened, or was first reported, on that day.

## Run it

```
python3 main.py
```

This writes `entry.png` (1024x1024, under 1 MiB) into the current directory, or into `$MAKEFUN_OUTPUT_DIR` when set. The program is deterministic: two runs produce byte-identical output. It uses Pillow when available and otherwise copies the shipped render verbatim, so the output is the same either way.

## Files

- `main.py` — the program that draws the front page
- `entry.png` — the rendered front page
- `SELF-REVIEW.md` — self-review scores against the 100-point rubric
