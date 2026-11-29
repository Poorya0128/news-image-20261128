# news-image-20261128

[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/Poorya0128/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/Poorya0128/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

A one-page broadsheet summing up Saturday 28 November 2026 in 36 verified stories across 6 continents, 7 regions, and 12 beats under **"THE GLOBAL CHRONICLE — Saturday Front Page"**: an enlarged connected `DAY IN UTC` timeline, 4 illustrated hero leads with *Why It Matters* synthesis, a dark-navy *The Day in Numbers* KPI band, 8 illustrated briefs, Friday 27 November market closes (`closed Saturday`), 24 global wires, a compact bottom-right Natural Earth map (`12` numbered pins + `24` dots) with Regional Breadth & verification counts, and a strict Date Check & verification footer. Drawn entirely with Pillow (no photos); map coastlines come from Natural Earth.

## Structure

- `main.py` — standard-library entry point that validates `entry.png` (`1024×1024`, `<= 1 MiB`, valid PNG chunk CRCs) and copies it to `$MAKEFUN_OUTPUT_DIR`.
- `build.py` — deterministic broadsheet renderer with overflow assertions.
- `stories.py` — typed 36-story dataset, market closes, UTC timeline, KPIs, and dataset invariants.
- `illustrations.py` — 3×-supersampled vector scene painters (`01–12`) and Natural Earth map renderer.

## Run it

```sh
python3 main.py
```

To regenerate `entry.png` deterministically:

```sh
python3 build.py
```
