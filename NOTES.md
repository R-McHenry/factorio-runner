# Run 13: city blocks

A rail city-block megabase, played by robots and build commands alone (no character, no items made by script).
`fk` starts and steps the game; the drawing is this folder's own Python, pasted as ghosts that robots fill.
"Stands" below means it was seen working in the real game (`.game/main`). "Drawn" means only code.

## Start
- `start.py`: seed 1, rail-world preset, **cliffs off, water and trees half**, enemy expansion off, slower evolution over time, **nests left on**.
  Changed because a city grid needs flat dry ground. Seed 1 is the best of eight looked at.
- Space Age on, Nauvis. The toolkit's starter kit, unchanged.
- Benches (`lib/bench.py`, surface `flat` of `.game/raillab`) are **free**: ghosts are revived there from nothing. None of that is in the real game.

## What stands (about 60.5 game hours)
1. **Seed base** (`seed/s01 .. s25`, in order), near spawn: first plates, circuits, oil, robots. Now mostly a robot factory, gears and the military labs.
2. **City** of 5 x 5 blocks (`city.py` PLAN), one-way streets every 96 tiles from x=137, y=-95. Trains are one locomotive and two wagons.
   Rows from the north, columns from the west:
   | | 0 | 1 | 2 | 3 | 4 |
   |-|-|-|-|-|-|
   | 0 | steam (72 boilers), plastic store | oil, plastic, sulfur | iron mine | copper mine 2 | red circuits |
   | 1 | copper mine, stores, workshops | iron smelter | copper smelter | copper smelter 2 | iron mine 2 |
   | 2 | steel | circuits | coal mine, fuel stop | red and green packs | blue packs |
   | 3 | steel 2 | 72 labs | circuits 2 | iron smelter 2 | iron smelter 3 |
   | 4 | purple packs | red circuits 2 | red circuits 3 | iron mine 3 | iron smelter 4 |
3. **Stone** (`seed/s37.py`): drills west of the seed, 24 brick furnaces, a station on the first street's west side.
4. **Workshops** (`seed/s38.py`, `lib/mall.py`, list in `mall.json`): eight groups of four, beside the rail-fed stores in block (0,1).
5. **Guards**: about 560 gun turrets (`lib/post.py auto`), refilled by robots (`lib/ammo.py top`).

6. **North column** (streets one and two blocks north of (0,0)): (0,-1) acid and processing units, (0,-2) light structures and yellow packs.
   Robot frames come by robot from the seed (`s50`), acid water from a pump at (75,-33) (`s47`).
7. **Fire ring** (`s42 .. s45`, `s48`): flamethrower turrets round the whole city on one crude pipe fed by the city's own wells; forts of guns and fire at the sides the raids use.
8. **Forward depots** (`s46`): requester chest, hand, provider chest at (500,390) and (604,392), so repair robots fetch guns and magazines near the front.
9. **Rocket**: silo ordered at the workshop (205,54), electric engines short (68 of 200 when last looked at); solid fuel, rocket fuel and concrete at the seed (`s49`). Nothing launched.

Measured in the real game (ten-minute windows, best seen): red 117 a minute, green 105, blue 69, purple 21 for a while (held by red circuits and coal);
iron plates 3,960, iron ore 5,208, green circuits about 1,300; power 35 to 67 MW.
All 72 city labs run on red, green, blue and purple packs brought by train; four seed labs do the military ones.
Yellow packs are made from processing units, light structures and frames, and labs used them (56.6 h). Power has reached 82 MW.
Research done: 70+ technologies, among them laser turrets, automation 3, logistics 3, effect transmission, flamethrowers, rocket silo.

## Times the game was loaded back (each lost work, each is a mark against this run)
1. 20.33 h -> 19.15 h: biters killed the 1,000 degree reactor and its explosion took the seed base.
2. 21.2 h -> 19.25 h: raids wrecked the workshops; the nests were cleared first the second time.
3. 39.8 h -> 33.65 h: a nest campaign ran unattended through a blackout for six hours of game time. `run()` now stops on a blackout.
4. 34.2 h was kept, then 36.0 h -> 35.46 h: raiders cut the water main of the steam plant. The west side was guarded first the second time.
5. 48.7 h -> 48.2 h: a strike on the nest at (800,380), 64 turrets set down by robots, cost about 300 robots and 250 turrets. No more strikes.
6. 52.4 h -> 48.2 h: blackout. Coal trains stood behind full unloading stops.
7. 50 h -> 48.2 h: robots spread over a long ghost list while raids came; flamethrower research had not been put first.
8. 52.05 h -> 51.13 h: forts out of magazines and overrun, power falling.
9. 55.2 h -> 54.93 h: blackout again from trains waiting on each other. The guard had printed its coal warning; my own output filter hid it.
10. 65.43 h -> 65.27 h: blackout. New coal trains were set down on other items' platforms, were loaded with circuits there and unloaded them on the steam plant's belts.
11. 71.1 h -> 70.9 h: blackout. The steam plant's stop let one coal train come at a time, 1,600 coal a minute, and 107 MW burns more. Now two may come.

## What went wrong and what answered it
- The kit's spidertron was lost in a raid at (507,103): `raid.py` has no rule for turning back.
- Reactor stopped with 50 spent cells (no hand took them out): black start from six solar panels (`seed/s29.py`, `island.py`). It is out of fuel for good.
- The water main was cut by my own removal order (s35, one tile too wide); no steam, no robots. A joint taken out by a robot with charge left let the pipe link up.
- Trains locked up: loaded trains held loading stops, empty ones unloading stops. Counted stops, 24 depots and a parking interrupt cured it.
- Guards, poles and ports set down by code took cells the drawing needed, and belts stayed missing without a ghost. `lib/reserve.py` now keeps those cells; `lib/verify.py fix` compares every part with the drawing.
- Research sat for hours on logistics-3, which needs purple packs.
- Workshops stopped because their provider chests were full of old stock: `lib/drain.py`.
- A pipeline longer than 320 cells stops flowing at all, and pipes joined through fire turrets count as one: the ring stopped the refineries too. Three pumps and one cut (`s48`).
- The parking interrupt is only looked at when a train leaves. A train waiting for a full stop never parks: `lib/park.py` sends it to a depot, each game minute.
- Yellow magazines hardly hurt big biters. Every gun gets piercing ones.
- Raids kill trains and nothing puts them back: iron ore fell to two trains and the smelters starved beside full mines. `lib/fleet.py` holds the count per line and sets down what is missing.
- Robots finish a short ghost list; `defend.py` lays defence by priority (`defence.json`) a little at a time.

## Rebuild
`python challenge/start.py .game/main 1`, `seed/s01 .. s50` in order, then `step.py yard`, `step.py ports`, `step.py block i j` for each block, `step.py go LINE i j SIDE` for each train.
Each round: `KEEP=1 ARMS=all bash dl.sh ROUNDS WIDTH` (workshops, defence, magazines, trains, coal, save).

## Next
Fleet and iron back, empty guns filled; silo placed and a rocket launched; second coal supply (mined 1,550 a minute, burned up to 1,900); military labs' requester chest given back at (8,50).
