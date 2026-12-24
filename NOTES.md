# Run 20: base game, no Space Age

Branch `run/20-base-game`. Started 24 December 2026, 19:57 UTC. Goal: 100 rocket parts and a launch, then space science, then growth.

## How the start was made base-game
- `mod-list.json` turns elevated-rails, quality, recycler and space-age off. It goes to `.game/main/mods/` before
  `python -m fk sim start --kickoff --folder .game/main`. Same map and same standard kit as every run; kit not adjusted.
- `pack/` is the base game's facts, read with the toolkit's `tools/read_*.py --mods-dir ... --out challenge/pack`.
  The toolkit finds it by a link `fk/facts/data/packs/base-game -> challenge/pack` (`ln -s`, made by hand on a new machine)
  and the environment `FK_PACK=base-game`.

## Rebuild
1. `export PYTHONPATH=$PWD FK_PACK=base-game`, the link above, the mod list above, FK_FACTORIO set.
2. `python challenge/draw4.py` (and later `draw*.py`; the highest number draws all before it): writes `layouts/*.fkp` and `*.hook`.
3. In order: `challenge/play.sh open 200 --fresh`, then `mall`, `science`, `blue`, `grow`, and so on. Each plan ends in a `save`
   the next one starts `from`. When an earlier plan changed, every later one needs `--fresh`.

## Played in the real game (planner, headless 2.1.28)
| save | game time | what stands |
|---|---|---|
| smelting | 0h41 | reactor plant, robots' benches, iron and copper arrays (24 stone furnaces each) |
| mall | 1h18 | bus, green circuits, steel, mall |
| science | 2h03 | red and green packs, 28 labs, second halves of the arrays |
| blue | 2h30 or so | mall's second line, kit's oil field (basic), red circuits, engines, blue packs |
| bluer | 2h58 | 100 blue packs made; about 30 red, 30 green and 10-45 blue a minute |

## Lessons
- A small pole needs wood: 11 missing small poles kept `built` waiting and cost two game hours. Medium poles from then on.
- A belt that hops underground straight after a corner loses a lane; `World.path` refuses it.
- The toolkit's router does a block of 700 pieces in 5 s; everything since blue is routed, only the bus is drawn by hand.
- The kit's spidertron takes chests' content into its trunk; it is sent away at 30,-50 at second 5.
