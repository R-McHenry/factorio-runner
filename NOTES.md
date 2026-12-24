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

| grown2 | 5h03 | everything red, green and blue packs open on the way to the rocket |
| ported / advx | 5h09 / 6h45 | roboport maker, 9 more roboports down the east side, bus east, purple and yellow blocks, southern oil (7 wells, 4 refineries) |
| adv | 7h23 | first 21 purple and 33 yellow packs |

Order of plans: open, mall, science, blue, grow, adv (stopped by hand at 6h45 and saved: `fk sim stop`, `fk sim save advx`), adv2,
iron (stopped by hand at 7h37, `fk sim save ironx`), hold, bots. `iron2`, `west`, `west2`, `west3` are a first try that was lost and given up (below).

### The try that was lost (played, 7h37 to 10h20)
The eastern mine ran, its smoke reached nests at (384,-128), (192,-288) and (480,-64), and biters broke it twice (550 entities). Behind it:
home's two iron columns ran out at about 8h20, so the mall made no rounds, no guns, no drills; and the first paste of guns had been refused because the map there was not made yet.
`hold` starts again from 7h37: iron to the head of the bus, rounds and 55 guns first.

Where things stand: bus rows 25 copper, 29 iron, 33 circuits, 34 steel, 37 red circuits, x 37 to 171. Purple/yellow block (172..262, 16..110), southern oil (172..262, 112..160),
its wells (168..192, 234..244), eastern iron ore (276..303, -68..-42) with smelting at (196..270, -65..-20), labs (115..157, 66..80).

## Only drawn so far (not yet played, unless the table above says so)
- `plant2`: the reactor's other half, 20 to 40 MW. `iron3`: eastern iron, 15 plates/s to the bus and up to 3 steel/s.
- `gc2`, `rc2`: 8 green and 1.5 red circuits a second more. `guard`: 30 gun turrets on the north side.
- `benches`, `concrete`, `silobench`, `silo`: robot-fed, wait for logistic-system.
- `draw8.py` / `copperw`: 8.6M copper field at (-406,216), one belt of ore to the home arrays.

## Lessons
- A small pole needs wood: 11 missing small poles kept `built` waiting and cost two game hours. Medium poles from then on.
- A belt that hops underground straight after a corner loses a lane; `World.path` refuses it.
- Storage chests take anything robots put away: a product chest of that kind needs its filter set, or it fills with what was cleared.
- A roboport must hang on poles within an OLDER port's reach, never on the poles of the block it is to construct.
- A layer's hook wires need the other pole pasted already; `hook LAYER` in a .px runs them again.
- The research queue holds seven: an `on ... repeat 1m when alert no-research` line fills it again.
- `end` in a plan is a time on the game's clock, not from the plan's start.
- With advanced oil and all light oil cracked, a full gas line stops the refineries and starves rocket fuel; three of the four light crackers were taken out.
- `fk paste` over chunks the map has not made is refused whole, and `built` of it is then true at once: run `lua/chunks.lua` first.
- `research` only adds to the end of the queue; `lua/research.lua` sets the queue in order of want.
- The home iron patch (279k) lasts about eight hours at 15 a second with only two mining columns on it; watch it by 6h.
- The toolkit's router does a block of 700 pieces in 5 s; everything since blue is routed, only the bus is drawn by hand.
- The kit's spidertron takes chests' content into its trunk; it is sent away at 30,-50 at second 5.
