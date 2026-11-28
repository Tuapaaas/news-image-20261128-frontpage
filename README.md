# The World in One Day — 28 November 2026

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Tuapaaas/news-image-20261128-frontpage/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Tuapaaas/news-image-20261128-frontpage/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A newspaper front page that sums up Saturday 28 November 2026 in a single
image. Eight stories from one day around the world — a school blast in
Afghanistan, a record drone night over Ukraine, a missile intercepted over
Riyadh, an aid-worker strike in Gaza, Victoria's election upset, Taiwan's
vote under Chinese pressure, Germany's record budget, and a cult-leader
conviction in Kenya — plus the day's market moves in a footer strip. The
image is drawn from scratch with Pillow (`tools/render.py`): every headline,
deck and pictogram is original artwork, no photographs, no copied art.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=out node main.ts
```

This copies `entry.png` (1024×1024, under 1 MiB) to `out/entry.png`.
Re-running it writes the exact same bytes every time.
