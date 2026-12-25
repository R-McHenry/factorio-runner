# Run 13: city blocks

A rail city-block megabase, played by robots and build commands alone (no character, no items made by script).
`fk` starts and steps the game; the drawing is this folder's own Python, pasted as ghosts that robots fill.
"Stands" below means it was seen working in the real game (`.game/main`). "Drawn" means only code.

## Start
- `start.py`: seed 1, rail-world preset, **cliffs off, water and trees half**, enemy expansion off, slower evolution over time, **nests left on**.
  Changed because a city grid needs flat dry ground. Seed 1 is the best of eight looked at.
- Space Age on, Nauvis. The toolkit's starter kit, unchanged.
- Benches (`lib/bench.py`, surface `flat` of `.game/raillab`) are **free**: ghosts are revived there from nothing. None of that is in the real game.

## What stands (about 72 game hours; all of this was seen in the real game)
1. **Seed base** (`seed/s01 .. s25`), near spawn: robots, robot frames, electric engines, solid and rocket fuel, concrete.
2. **City** of 5 x 5 blocks (`city.py` PLAN), one-way streets every 96 tiles from x=137, y=-95, and a **north column** of two blocks. One locomotive, two wagons; about 69 trains, 40 depots.
   Rows from the north, columns from the west:
   | | 0 | 1 | 2 | 3 | 4 |
   |-|-|-|-|-|-|
   | -2 | light structures, yellow packs | | | | |
   | -1 | acid, processing units | | | | |
   | 0 | steam (84 boilers, 151 MW built), plastic store | oil, plastic, sulfur | iron mine | copper mine 2 | red circuits |
   | 1 | old copper mine, stores, workshops | iron smelter | copper smelter | copper smelter 2 | iron mine 2 |
   | 2 | steel | circuits | coal mine (two loading platforms) | red and green packs | blue packs |
   | 3 | steel 2 | 72 labs | circuits 2 | iron smelter 2 | iron smelter 3 |
   | 4 | purple packs | red circuits 2 | red circuits 3 | iron mine 3 | iron smelter 4 |
3. **Stone** (`seed/s37.py`), **workshops** (`seed/s38.py`, `lib/mall.py`, `mall.json`): two groups by list, one for magazines.
4. **Defence**: 938 gun turrets on piercing magazines, and a **fire ring** of flamethrower turrets round the city on one crude pipe with three pumps
   (`s42 .. s45`, `s48`, `lib/repump.py`; forts `s44`; list `defence.json`; `defend.py`). Before it was whole raids took 100 to 500 parts each; since 63 h few get in.
5. **Rocket silo and platform** (`seed/s51.py`, `lib/rocket.py`, `lib/cargo.py`, `lib/star.py`, `lib/stardo.py`): first launch at 63.7 h. The platform Star over Nauvis catches chunks, crushes them and makes space packs;
   the landing pad (`seed/s52.py`) got 614 at 66 h, robots gave them to the labs, and **the logistic system** was researched with them.
6. **Requester chests** (after the logistic system): `lib/balance.py`, `requests.json`. Robots level the two halves of a station, carry red circuits to purple and blue, copper to red circuits, packs to labs.
7. **North copper field** (`seed/s53.py`): 139 drills on provider chests outside the streets, robots carry the ore 40 tiles to the loading chests of block (3,0).

Measured in the real game (ten-minute windows, best seen): red 117 a minute, green 105, blue 104, purple 46, yellow 21, space about 24 on the platform;
iron plates 5,220, copper plates 3,250 (1,750 before the north field and red belts), coal 2,580, red circuits 588, power 123 MW, 884 building and 840 cargo robots.
Seven kinds of packs have been made and used, space among them.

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
- The ring's pumps stood still after a dry spell with a full pipe before them; taken up and set down again they ran.
- A half-built train in a siding jammed the main street when another train came to the same platform: `lib/park.py` takes such a train up.
- Each wagon of a station feeds its own rows. One wagon's chests ran full, the other's empty, and half of every smelter stood still: requester chests on the empty side.
- A yellow belt's one lane (450 a minute) was the hidden limit in three places: ore for steel furnaces, rails for purple packs (exactly 45 packs a minute), copper for cable. Red belts (`lib/redbelt.py`).
- Two-item trains waited for the slow item while the other was needed: `MIX` in `step.py` lets them go part loaded.
- Robots cannot build what they have no parts for, and the city's circuits were only in rail chests: `lib/openitem.py`.
- Wagons are locked to their item (`lib/lock.py`).
- Robots finish a short ghost list; `defend.py` lays defence by priority (`defence.json`) a little at a time.

## Rebuild
`python challenge/start.py .game/main 1`, `seed/s01 .. s53` in order, then `step.py yard`, `step.py ports`, `step.py block i j` for each block, `step.py go LINE i j SIDE` for each train.
Each round: `KEEP=1 ARMS=all bash dl.sh ROUNDS WIDTH` (workshops, defence, magazines, trains, coal, save).

## Next
Blue belts for the steam plant's one coal feed (it carries 1,800 a minute, 120 MW). Purple beyond 45 a minute. More batteries for frames (yellow is held at about 20). Cable rows of the circuit blocks on red belts.
Not started: other planets, thrusters, nuclear power after the first reactor.
