[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/AdnanBoot/news-image-20261206-entry/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/AdnanBoot/news-image-20261206-entry/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# World News — Sunday, 6 December 2026

A deterministic 1024×1024 broadsheet summary of world news for **Sunday, 6 December 2026**, built for the [make.fun news-image-20261206](https://make.fun/bounty/news-image-20261206) competition.

## Design

Rendered offline with Python + Pillow using system DejaVu Serif Bold and DejaVu Sans fonts on a warm ivory broadsheet canvas (`#F7F2E7`) with paper cards (`#FCF9F2`), navy ink (`#132238`), burgundy lead accents (`#7D1E28`), and teal secondary accents (`#0D5C63`):

- **Masthead & Dateline**: `WORLD NEWS — SUNDAY, 6 DECEMBER 2026` with prominent `Sunday, 6 December 2026` banner
- **Stats Strip**: Key verified figures (`1961`, `26`, `600,000+`, `< $41,000`)
- **Broadsheet Grid**: Lead story (Fort Hood execution) + 6 supporting story panels (Strait of Hormuz, Fujian tunnel fire, Balochistan mine attack, Ukraine casualties, Waltz / Sarov, Bitcoin & Nvidia)
- **Footer Briefs**: Six concise world, India, and sport briefs

## Sources

All facts and attributed figures are drawn exclusively from `NEWS_VERIFICATION_20261206.md`, compiled from Reuters, SimpleLife.news, Jabulani Radio, WH News, massive.news, news-live.in, The Daily Jagran, and the Hansen Intel Report on 6 December 2026.

## Re-render & Verify

Re-render `entry.png` deterministically (requires Python 3, Pillow, and system DejaVu fonts):

```bash
python3 draw.py
```

Verify `entry.png` against `EXPECTED_SHA256` and copy to `MAKEFUN_OUTPUT_DIR` (defaults to `/output`, Python standard library only):

```bash
MAKEFUN_OUTPUT_DIR=/tmp/news06_out python3 main.py
```
