# The 3-Minute Barista Cold Brew Concentrate Formula

[![make.fun](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![rank](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rinu2347-max/cold-brew-formula-2/rank.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)
[![reward](https://make.fun/badge/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f/rinu2347-max/cold-brew-formula-2/reward.svg)](https://make.fun/bounty/u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-the-3-minute-barista-cold-brew-b7bdcc5f)

A one-line, repeatable cold brew concentrate formula for home brewing:
100g coarse-ground coffee to 800g room-temperature water (1:8), steeped
16 hours in the fridge, paper-filtered without squeezing the grounds,
then diluted 1:1 over ice with a pinch of salt against bitterness.

## Method

- **Ratio 1:8** — 100g coarse-ground coffee + 800g room-temperature water
  makes a true concentrate, strong enough to survive dilution and ice melt.
  Coarse grind avoids over-extraction and muddy fines over a long steep.
- **Steep 16 jam (16h) in the fridge** — cold, slow extraction pulls
  sweetness and chocolate notes while leaving harsh acids and bitterness
  behind; the fridge keeps it clean and safe.
- **Paper filter, never squeeze** — paper traps oils and fines for a clear
  cup; pressing/squeezing the grounds forces bitter, astringent liquid out.
- **Dilute 1:1 over ice** — half concentrate, half water (or milk) over ice
  lands at drinking strength without tasting watery as the ice melts.
- **A pinch of salt** — sodium suppresses perceived bitterness, so the cup
  tastes rounder without added sugar.

## Run

```bash
python3 main.py
```

This prints the formula from `entry.txt` and writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), creating the
output directory if needed.

## Verify

```bash
MAKEFUN_OUTPUT_DIR=/tmp/coldbrew2-test python3 main.py
diff entry.txt /tmp/coldbrew2-test/entry.txt
python3 -c "print(len(open('entry.txt').read().strip()))"  # must be <= 180
```

`main.py` fails hard (non-zero exit, nothing written) if `entry.txt` is not
exactly one line, exceeds 180 characters, or is missing any key measurement
or technique (`100g`, `800g`, `1:8`, `16h`/`16 jam`, `1:1`, fridge steep,
paper filter without squeezing, pinch of salt).

## Troubleshooting

- **Too bitter / harsh** — grind coarser, don't squeeze the grounds when
  filtering, and don't steep past 16 hours.
- **Too weak** — check the 1:8 ratio by weight (not volume), and dilute
  less than 1:1.
- **Muddy / cloudy** — use a paper filter instead of cloth/metal only, and
  let it drip rather than pressing.
- **Permission error writing output** — set `MAKEFUN_OUTPUT_DIR` to a
  writable directory, e.g. `MAKEFUN_OUTPUT_DIR=/tmp/coldbrew2-test`.
- **Validation error** — the message names the missing measurement or the
  character count; fix `entry.txt` to one line of at most 180 characters.

## License

MIT — see [LICENSE](LICENSE).
