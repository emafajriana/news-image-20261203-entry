# The World in One Page — Thursday 3 December 2026

[![Rank](https://make.fun/badge/news-image-20261203/emafajriana/news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/emafajriana/news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203)
[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)

**46 dated stories, 10 regions, 12 drawn scenes: Kim in Beijing, Alaska quake, Buffett at 96 — Thursday 3 December 2026.**

An entry for the [make.fun](https://make.fun/bounty/news-image-20261203) news-image bounty: one program that draws the whole front page of 3 December 2026 from code and writes it to `entry.png` — no photos, no borrowed art, no network.

## What the page holds

- **3 hero scenes** (drawn, not photographed): Kim Jong Un's armoured train rolling into Beijing on his first state visit to China; the magnitude 7.5 quake off Alaska's Aleutian Islands with its tsunami warning; Warren Buffett, dead at 96, with the tributes pouring in.
- **A world map panel** with numbered dots on the ten biggest stories, and a legend naming each one.
- **A UTC timeline strip** of the day in order, anchored on the true market opens (Tokyo 00:00, London 08:00, New York 14:30 UTC).
- **9 more drawn scenes**: Michael Caine at 93, the UN war-crimes report on Lebanon, Iran's Starlink use, the Mexico quake, OpenAI vs Apple, the Gaza clinic strike, China's space-weapon test, Nvidia's slide, Pantone's 2027 Colour of the Year.
- **34 more stories** in the grid below — two columns, region-tagged, from Myanmar's bus crash to New Zealand's gas warning.

Every story was researched live on 3 December 2026 from news search and an aggregator covering 519 publisher sites; the two deaths (Buffett, Caine) are dated honestly — both died on Tuesday 1 December, and the 3 December news is the tributes and the market reaction.

## How it is drawn

`main.py` (Python 3.13, standard library only) renders the page with:

- `font.py` — a hand-drawn 5x7 bitmap font, so no font files are needed.
- `render.py` — a raster canvas (pixels, shapes, text) and a zlib PNG writer.
- `scenes.py` — the 12 vector scenes plus the blocky world map.
- `data.py` — the 46 stories and the timeline.

The program is deterministic: every run writes the same bytes.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# writes out/entry.png — 1024x1024, under 1 MiB
```
