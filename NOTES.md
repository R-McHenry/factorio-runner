# Run 13: city blocks

A rail city-block megabase, played by robots and build commands alone (no character, no items made by script).
`fk` starts and steps the game; the drawing is this folder's own Python, pasted as ghosts that robots fill.
"Stands" below means it was seen working in the real game (`.game/main`). "Drawn" means only code.

## Start
- `start.py`: seed 1, rail-world preset, **cliffs off, water and trees half**, enemy expansion off, slower evolution over time, **nests left on**.
  Changed because a city grid needs flat dry ground. Seed 1 is the best of eight looked at.
- Space Age on, Nauvis. The toolkit's starter kit, unchanged.
- Benches (`lib/bench.py`, surface `flat` of `.game/raillab`) are **free**: ghosts are revived there from nothing. None of that is in the real game.

## What stands (48.7 game hours)
1. **Seed base** (`seed/s01 .. s25`, in order), near spawn: first plates, circuits, oil, robots. Now mostly a robot factory, gears and the military labs.
2. **City** of 5 x 5 blocks (`city.py` PLAN), one-way streets every 96 tiles from x=137, y=-95. Trains are one locomotive and two wagons.
   Rows from the north, columns from the west:
   | | 0 | 1 | 2 | 3 | 4 |
   |-|-|-|-|-|-|
   | 0 | steam (72 boilers), plastic store | oil, plastic, sulfur | iron mine | copper mine 2 | red circuits |
   | 1 | copper mine, stores, workshops | iron smelter | copper smelter | copper smelter 2 | iron mine 2 |
   | 2 | steel | circuits | coal mine, fuel stop | red and green packs | blue packs |
   | 3 | steel 2 | 72 labs | circuits 2 | iron smelter 2 | iron smelter 3 |
   | 4 | purple packs | red circuits 2 | red circuits 3 (being built) | iron mine 3 | iron smelter 4 |
3. **Stone** (`seed/s37.py`): drills west of the seed, 24 brick furnaces, a station on the first street's west side.
4. **Workshops** (`seed/s38.py`, `lib/mall.py`, list in `mall.json`): eight groups of four, beside the rail-fed stores in block (0,1).
5. **Guards**: about 560 gun turrets (`lib/post.py auto`), refilled by robots (`lib/ammo.py top`).

6. **Fire** (`seed/s42.py`, pasted at 48.7 h, being built): crude from the seed's wells by pipe along the west and south edges, 20 flamethrower turrets in it.

Measured in the real game (ten-minute windows, best seen): red 117 a minute, green 105, blue 69, purple 21 for a while (held by red circuits and coal);
iron plates 3,960, iron ore 5,208, green circuits about 1,300; power 35 to 67 MW.
All 72 city labs run on red, green, blue and purple packs brought by train; four seed labs do the military ones.
Research done: 70+ technologies, among them laser turrets, automation 3, logistics 3, effect transmission, flamethrowers, rocket silo.

## Times the game was loaded back (each lost work, each is a mark against this run)
1. 20.33 h -> 19.15 h: biters killed the 1,000 degree reactor and its explosion took the seed base.
2. 21.2 h -> 19.25 h: raids wrecked the workshops; the nests were cleared first the second time.
3. 39.8 h -> 33.65 h: a nest campaign ran unattended through a blackout for six hours of game time. `run()` now stops on a blackout.
4. 34.2 h was kept, then 36.0 h -> 35.46 h: raiders cut the water main of the steam plant. The west side was guarded first the second time.
5. 48.7 h -> 48.2 h: a strike on the nest at (800,380), 64 turrets set down by robots, cost about 300 robots and 250 turrets. No more strikes.

## What went wrong and what answered it
- The kit's spidertron was lost in a raid at (507,103): `raid.py` has no rule for turning back.
- Reactor stopped with 50 spent cells (no hand took them out): black start from six solar panels (`seed/s29.py`, `island.py`). It is out of fuel for good.
- The water main was cut by my own removal order (s35, one tile too wide); no steam, no robots. A joint taken out by a robot with charge left let the pipe link up.
- Trains locked up: loaded trains held loading stops, empty ones unloading stops. Counted stops, 24 depots and a parking interrupt cured it.
- Guards, poles and ports set down by code took cells the drawing needed, and belts stayed missing without a ghost. `lib/reserve.py` now keeps those cells; `lib/verify.py fix` compares every part with the drawing.
- Research sat for hours on logistics-3, which needs purple packs.
- Workshops stopped because their provider chests were full of old stock: `lib/drain.py`.

## Rebuild
`python challenge/start.py .game/main 1`, `seed/s01 .. s39` in order, then `step.py yard`, `step.py ports`, `step.py block i j` for each block, `step.py go LINE i j SIDE` for each train.
Each round: `bash day.sh ROUNDS MINUTES` (workshops, guards, magazines, poles, trains); `step.py repair` lays everything drawn again.

## Next
Fire line finished; a chemistry block north of the city (acid, batteries, processing units), then robot frames, light structures, yellow packs. A second coal mine.
