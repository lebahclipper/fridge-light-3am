# Your Fridge Light Saw Everything at 3 A.M.

[![make.fun · u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![rank](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/lebahclipper/fridge-light-3am/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)
[![reward](https://make.fun/badge/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d/lebahclipper/fridge-light-3am/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d)

A make.fun bounty entry: one line of 160 characters or fewer, spoken by the
fridge light at 3 a.m. while somebody eats a specific leftover — naming the
leftover, the excuse mumbled in the moment, who gets blamed at breakfast, and
turning on its last clause.

## The entry (154 characters)

> I light up at 3 a.m. for cold lasagna, eaten by hand: 'Just evening it out.' At breakfast he'll blame the cat — who, unlike him, was asleep on his pillow.

## Run

```sh
python3 main.py            # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or a directory of your choice
```

`main.py` is standard-library only and deterministic: it validates the gate
(UTF-8, 1–160 characters, a single line, not blank) before writing
`entry.txt` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
