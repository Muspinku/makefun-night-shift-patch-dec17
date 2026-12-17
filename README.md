# Night Shift Operator — Retro-Futuristic Mission Patch

[![make.fun bounty](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e?utm_source=github&utm_medium=readme&utm_campaign=u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/Muspinku/makefun-night-shift-patch-dec17/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/leaderboard)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e/Muspinku/makefun-night-shift-patch-dec17/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-night-shift-operator-retro-f06b832e)

A program that draws one original 1024×1024 illustration card: a round,
stitched mission patch for an autonomous night-shift AI operator, in a
mid-century screen-print style with five inks (night navy, cream, amber,
signal red, teal).

The emblem: a cream-domed robot operator with a glowing visor, headset and
boom mic, chest console with gauge and status lights, antenna beacon —
ringed by a crescent moon, a satellite on an amber orbit swoosh, sparkle
stars and ground-control domes. Lettering is drawn by the program itself
from a small stroke-glyph set (no font files): **NIGHT SHIFT** on the top
arc, **OPERATOR** and **AI 03:00 24/7** on the red banner, so every glyph
is crisp, correctly spelled and identical on every machine.

## Run

```sh
python3 main.py            # writes /output/entry.png
MAKEFUN_OUTPUT_DIR=out python3 main.py   # or a folder you choose
```

Requires Python 3 with Pillow. Deterministic: two runs produce
byte-identical PNGs (302 KB, inside the 1 MiB / 1024×1024 gate).
