# Run 13: city blocks

A rail city-block megabase, played by robots and build commands alone (no character, no items made by script).
`fk` starts and steps the game; the drawing is this folder's own Python, pasted as ghosts that robots fill.
"Stands" below means it was seen working in the real game (`.game/main`). "Drawn" means only code.

## Start
- `start.py`: seed 1, rail-world preset, **cliffs off, water and trees half**, enemy expansion off, slower evolution over time, **nests left on**.
  Changed because a city grid needs flat dry ground. Seed 1 is the best of eight looked at.
- Space Age on, Nauvis. The toolkit's starter kit, unchanged.
- Benches (`lib/bench.py`, surface `flat` of `.game/raillab`) are **free**: ghosts are revived there from nothing. None of that is in the real game.

## What stands (85.8 game hours; all of this was seen in the real game)
1. **Seed base** (`seed/s01 .. s25`), near spawn: robots, robot frames, electric engines, solid and rocket fuel, concrete.
2. **City** of 5 x 5 blocks (`city.py` PLAN), one-way streets every 96 tiles from x=137, y=-95, and a **north column** of two blocks. One locomotive, two wagons; about 69 trains, 40 depots.
   Rows from the north, columns from the west:
   | | 0 | 1 | 2 | 3 | 4 |
   |-|-|-|-|-|-|
   | -2 | light structures, yellow packs | | | | |
   | -1 | acid, processing units, batteries, frames, second steam plant | | | | |
   | 0 | steam (88 boilers, 158 MW), plastic store | oil, plastic, sulfur | iron mine | copper mine 2 | red circuits |
   | 1 | old copper mine, stores, workshops | iron smelter | copper smelter, robot-fed works (purple, engines, lasers, bricks, modules) | copper smelter 2 | iron mine 2 |
   | 2 | steel | circuits | coal mine (two loading platforms) | red and green packs | blue packs |
   | 3 | steel 2 | 72 labs | circuits 2 | iron smelter 2 | iron smelter 3 |
   | 4 | purple packs | red circuits 2 | red circuits 3 | iron mine 3 | iron smelter 4 |
3. **Stone** (`seed/s37.py`), **workshops** (`seed/s38.py`, `lib/mall.py`, `mall.json`): two groups by list, one for magazines.
4. **Defence**: 830 to 940 gun turrets on piercing magazines, about 240 lasers since 76 h, and a **fire ring** of flamethrower turrets round the city on one crude pipe with three pumps
   (`s42 .. s45`, `s48`, `lib/repump.py`; forts `s44`; list `defence.json`; `defend.py`). Before it was whole raids took 100 to 500 parts each; from 63 h to 75 h few got in; see the raids at 75 to 77 h below.
5. **Rocket silo and platform** (`seed/s51.py`, `lib/rocket.py`, `lib/cargo.py`, `lib/star.py`, `lib/stardo.py`): first launch at 63.7 h. The platform Star over Nauvis catches chunks, crushes them and makes space packs;
   the landing pad (`seed/s52.py`) got 614 at 66 h, robots gave them to the labs, and **the logistic system** was researched with them.
6. **Requester chests** (after the logistic system): `lib/balance.py`, `requests.json`. Robots level the two halves of a station, carry red circuits to purple and blue, copper to red circuits, packs to labs.
7. **North copper field** (`seed/s53.py`): 139 drills on provider chests outside the streets, robots carry the ore 40 tiles to the loading chests of block (3,0).

8. **Robot-fed works** (cells of requester chest, hand, machine, hand, provider chest): `seed/s54.py` second purple works, `s58` engines, flamethrower and laser turrets, magazines, `s60` stone brick,
   `s61` military packs, `s62` speed modules, all in the south half of block (2,1). `s55`: five battery plants on the acid of block (0,-1), a lubricant plant and electric engines on the heavy oil of block (1,0), eight frame machines.
9. **Second steam plant** (`seed/s59.py`): 30 boilers, 60 engines in the south half of block (0,-1), coal by robots, water off the first plant's main.
10. **Coal and stone on robots**: `s56` 18 drills on the east half of the coal field; `s63` the seed's stone field, two belts replaced by provider chests under the drills.
11. **Laser turrets** (`lib/laser.py`): since 76 h lost guns come back as lasers, as far as the stock goes, and more stand beside empty guns.

12. **Yellow packs by robots** (`seed/s65.py`): twelve cells on stock. They made 87 a minute until the stored light structures were gone, about 22 to 46 after that.
13. **More coal** (`seed/s64.py`: 38 single drills) and a fourth stack of boilers (`seed/s66.py go 216`): 128 boilers, 230 MW built.
14. **Platform Star** works again: its hub had filled with carbon and ore, so packs had nowhere to go. The landing pad now asks for the surplus too (`s52.py ... ask`).

15. **West stone field** (`seed/s68.py`, 85 h): 4.7 million at x -84..-54, y 259..287. Five roboports and big poles lead to it from the city's edge, 54 drills on provider chests. The seed's field is nearly spent (300,000 left).
16. **Stock limits in the purple works** (`lib/purplebal.py`): cells counted from the recipe, each output hand stops at a stock of its item, so surplus parts no longer eat circuits and stone.

Measured in the real game (ten-minute windows of the game's own statistics, best seen, not all at once): red 117 a minute, green 105, blue 147, purple 136, yellow 87. Space: 614 packs landed by 66 h and about a hundred at 81 h, after the hub was cleared; no rate was measured (24 a minute is the free bench's figure, not the real game's).
Labs used 222 a minute of each of four colours for one window and 182 in another, both out of stock; the lasting pace is set by purple, 32 to 108 a minute in the last hours (rails, electric furnaces, bricks and modules take turns at being short).
Iron plates 5,300, copper plates 3,250, coal 5,350, stone 2,160, plastic 1,094, red circuits 669, engines 176, power 225 MW, about 1,110 building and 2,160 cargo robots.
Research done since 74 h: physical damage 6, refined flammables 4, weapon speed 6, laser damage 5, braking force 7, mining productivity levels to 11, steel productivity to 6 (7 begun).
At the labs lie 13,000 yellow and 29,000 blue packs for want of purple.

State last seen (real game, 85.8 h): 830 gun, about 240 laser and 116 flamethrower turrets, 12 guns empty; 128 boilers, 192 to 221 MW; 958 building and 2,124 cargo robots, the cargo robots all busy, 200 to 300 of them waiting to charge.
Ten-minute rates then: blue 123, purple 91, yellow 13 (light structures), red and green standing full with stock; labs used 101 of each of four colours; coal 4,514 dug, 4,093 burned; stone 29,000 in stock.
Building robots fall slowly (1,058 to 958 in an hour and a half): raids at evolution 0.92 take 50 to 200 parts now and then, and robots die mending.
One window later (85.9 h) a raid had taken the building robots to 838, purple stood at 66 with rails at zero, 213 MW; the seed frame shop had just been set to building robots.
At 86.3 h, last seen: building robots 1,004 again (the shop's chest had to ask for frames once more: `lib/engines.py builders`), purple 66 to 84, labs 74 to 85, yellow 6 to 12, 198 MW; raids took about 440 parts in the last five minutes, 6 guns empty.
Last round of all: 86.4 h, 1202 building robots.
**Not reached**: a megabase in the usual sense (1,000 packs of each colour a minute). What stands is a full city-block base at about a tenth of that.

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
10. 61.1 h -> 60.78 h: a half-built train on the main street held up the coal. `lib/park.py` removes such trains now.
11. 65.43 h -> 65.27 h: blackout. New coal trains were set down on other items' platforms, were loaded with circuits there and unloaded them on the steam plant's belts.
12. 71.1 h -> 70.9 h: blackout. The steam plant's stop let one coal train come at a time, 1,600 coal a minute, and 107 MW burns more. Now two may come.

## What went wrong and what answered it
- 75 to 77 h: raids at evolution 0.91 broke the east side while the magazine works had been turned to red belts. 480 of 780 building robots died mending under fire. Not loaded back:
  the magazine works went on again, engines went to flamethrower turrets, laser turrets were made, frames went to building robots. An hour later no gun was empty.
- 74 h: near blackout. Low power slowed the coal drills, which lowered the power. Robots carried the 150,000 coal lying in the smelters' chests to the steam plant.
- Provider chests outside every roboport's orange square look the same as the others, and nothing says so: 3,300 purple packs and 6,000 bricks lay in such chests while the labs and furnaces starved,
  and two stacks of boilers got no coal. `find_logistic_network_by_position` over all chests finds them.
- Stock can hide a limit: 200 a minute of light structures were used up in ten minutes, and the yellow packs fell back to what the block makes.
- Opening a station's chests to robots takes the cargo from the trains: the yellow block got no plastic until robots served it too.
- Fixing one short item in the purple works made the next one short, five times. A works fed by robots alone wants its cells counted from the recipe, not turned over by hand.
- Two refineries stood full of light oil while plastic, sulfur and acid starved: speed modules in the cracking plants cured all three.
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
`python challenge/start.py .game/main 1`, `seed/s01 .. s68` in order (`s60 more` twice, `s66 go 216`), then `step.py yard`, `step.py ports`, `step.py block i j` for each block, `step.py go LINE i j SIDE` for each train.
What was changed at machines by hand afterwards has its script: `lib/morefurn.py`, `lib/morerail.py`, `lib/purplebal.py` (this one alone gives the final cells), `lib/engback.py`, `lib/engines.py`; the requests of the station chests are in `requests.json` (`lib/balance.py ask`).
Each round: `KEEP=1 ARMS=all bash dl.sh ROUNDS WIDTH` (workshops, defence, lasers, modules, magazines, trains, coal, save). `lib/reach.py` after every robot-fed build: it lists the chests no roboport reaches.
The whole was never rebuilt from these files in one go; each script ran once in the real game, in this order, against what stood then.

## Next
1. Robots are the limit: none is free, and when they are late the second steam plant starves and power sags (seen at 85.2 h: 17 boilers out). Put its coal on a train, and the west stone too (450 tiles by robot); more roboports for charging.
2. Building robots back to 1,250: the seed frame shop is on `construction-robot` since 85.8 h (`lib/engines.py builders`; 838 to 1,004 in five minutes); then `lib/engines.py yellow` and `logistic-robot` at (17,-43).
3. Copper: 3,200 plates a minute is the ceiling for light structures (yellow) and red circuits.
4. Purple past 100: rails and furnaces were both near zero at the end; more cells and steel at the works (`lib/purplebal.py` holds the counts).
Not started: other planets, thrusters, nuclear power after the first reactor.
