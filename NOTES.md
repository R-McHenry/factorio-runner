# Run 21: rocket speedrun (least game time to the first launch, Space Age on)

## What stands (as of 24 Dec 2026, 20:30 UTC)
No launch yet. The design up to 48 labs on red+green is drawn; the opening is being tuned from the kit's real items.

- **Played from the kit (real items)**: opening only. Two boilers burning at 0:40, port charged at 4:00, automation researched at 7:20.
- **Bench only (free items, techs given)**: mall + iron line (360 plates/min from 12 drills); red+green base with 6 red machines: 59 green/min, 42 red/min.
- **Only drawn**: labs on blue, oil, steel, silo.

## How to rebuild
`python design.py` writes `out/*.fkp`; `python opening.py` writes `opening.plan`; `./try.sh p1 opening.plan` plays it from a fresh kit start in `.game/p1`. `./bench.sh FOLDER stage...` is the free bench.

## Learned
- The kit's port starts with 10 MJ of 100 and wants 5 MW. Robot trips are the first scarce thing: boilers first, nothing else in the air until they burn.
- Reactor warm to 500 degrees in ~170 s with four exchangers directly against it and no heat pipes.
- Every hand on a mixed belt gets a filter, else it holds an item its machine cannot use.
