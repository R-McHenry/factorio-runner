# Run 06: trains from the start

One Factorio 2.1.28 Space Age run, played by robots and build commands, with no player character.
The job began 19:57 UTC on 24 December 2026. Rail is the base's main transport.

## How to read this
**Played** means it happened in the real game (`.game/main`). **Drawn** means it exists only as a plan or script.
Bench tests ran in a separate free game (`.game/survey`: everything researched, items free). Nothing from it entered the real run.

## Where it stands (played, game minute 1775)
- **The Line**: one-way ring drawn as double track, eastbound y=55, westbound y=51, from x -390 to x 341, with a turn at x 54.
  Stub stations every 32 tiles on both sides, 32 stops (8 of them depots), 16 trains (loco, wagon, wagon, loco; stop limit 1).
  Everything heavy goes by rail: iron and copper ore, plates, steel, coal, crude, plastic, sulfur, and since minute ~1640 the west works' goods
  (processing units, low density structure, electric engines). Robots do the last stretch at home.
- **Coal**: a 212-tile stub at x 325 leads north to a 4.3 M field at (395,-155), 20 drills.
- **Power**: 36 MW of steam at (402,-190) between that field and the lake, used 21 to 27 MW. Two lines of big poles lead south.
- **Works**: iron and copper smelters (118..206, 70..130; copper now on steel furnaces and partly fast belts), steel works (231,97),
  oil works and home refineries (98..140,-24..5), red-green works (172..186,-20), blue works with labs (178..235,-45..0),
  west works (-130..-50,124..145), rocket silo (-112,172), low density structure and robot frames beside the copper station (208..221,66..80).
- **Robots**: about 230 logistic and 20 construction. Requester chests since minute 1546.
- **Space**: platform *Keel* over Nauvis makes space science; about 960 packs in stock.
- **Science**: all seven Nauvis and space packs are made: red, green, blue (45 a minute at best), military, space, production, utility.
- **Defence**: the spidertron shells nests with explosive rockets; about 55 gun posts, about 50 laser turrets at home, coal field, iron mine, blue works, steam plant.

## Rebuilding
Saves are lost with the machine. Run in this order: `s1_home.py`, `s2_rail.py`, `s3_copper.py`, `s4_redgreen.py`, then later stages.
Each script holds its functions; the calls were given one at a time from the shell as the stock allowed
(`python challenge/sN.py "call()"`), so the scripts are the parts and the log is the order.
- `tf/`: my game link, blueprint maker, line and station drawing, spidertron builder, state overview.
- `make_plant.py`, `make_chem.py`, `make_blue.py`: factory blocks designed and routed with fk. `out/*.fkp` are the results.

## What worked
- Drawing stations once (`tf/line.py`) and stamping them every 32 tiles.
- fk's router for every factory block: seconds, no findings.
- The spidertron for everything out of roboport reach.
- A logistic condition on output hands as the stock limit in the parts pods.

- Explosive rockets: 50 to 100 clear a nest of 20 buildings in under a minute of game time. Plain rockets are wasted on biters.
- Item requests on a plain chest (`care.feed`): robots fill it, so it stands in for a requester chest.
- Iron plates straight up to the platform: 1000 fit in one rocket and make 2500 packs, so Keel needs no metallic crushing and no furnace.

## What failed, and the fix
- **Went back to a save three times.** At minute ~883 the spidertron, left beside a nest, had died: back to minute 832. At minute 1427 a raid had taken
  52 drills and with them the coal of the power plant: back to minute 1385. All these stretches were played again differently; the lost ones do not count here.
- **A third time**: at minute 1789 the spidertron, hurt because no repair packs were left, led biters home, where its launchers are off, and died: back to minute 1755.
  Repair packs are made now, lasers stand round its place at home, and it goes out only at good health.
- **My own rockets wrecked my workshops**: the spidertron fired explosive rockets at biters inside the base. Four requester chests, which cannot be made before
  the logistic system, and most builder robots were gone. `spider.fire(False)` keeps its launchers quiet at home.
- The reactor ran dry twice: once jammed with spent cells, once for want of new ones. Steam replaced it.
- Two trains needing one single-track stub block each other: send one elsewhere by hand (`s12_guard.send`). Every stop now has a time limit.
- Hands filled steel and plate wagons with coal at fuel stops: wagon slots are filtered now (`care.wagon_filters`).
- The asteroid collector needs empty space from its front row on: only its rear two rows stand on floor.
- `launch_rocket` to a platform that already exists takes the hub as a *station*; `space_platform` as destination returned false.
- What the spidertron is not asked to carry it throws out, launchers included: `stockup` always asks for rockets.
- Fuel interrupt pointed at a smelter: deadlock. It points at the coal mine now.
- The coal train sat at smelter platforms when they were full: its stops have a 40 s limit.
- Hands left holding an item after a recipe change block the machine: `unstick()` rebuilds them.
- Poles landing in separate networks after a build: `tf/nets.py` shows what is dark.
- Wide removal boxes took things I wanted: keep them tight.

## Log (played, game minutes)
- 106 railway; 121 signals; 188 first trains; ~300 copper line; ~328 red-green works and 20 labs.
- 335 plastics and sulfur; then blue works, steel works, depots, line west to the 8.6 M copper field.
- ~830 west works; first nests cleared. ~990 blackout, reactor jammed.
- 1321 first rocket, platform Keel. 1330 home coal gone.
- 1370 far coal on the Line. 1384 steam plant. 1385..1427 played once and dropped (see above).
- 1385..1391 three eastern nests, then two north. 1438..1480 four rockets up with floor, machines and plates. 1488 space science.
- 1546 logistic system. 1600..1645 west goods train, production and utility science pod, three more depots, fuel stop, lasers.
- 1623 blackout: the plant's line ran through the coal mine's own poles; a second line stands now.
- 1690..1755 six nests cleared, second copper train, electric engines by rail, 7.2 MW more steam.
- 1756..1789 played once and dropped (see above). 1756..1768 five nests, 23 lasers. 1770 the west's spare copper train serves the blue works: blue science back to 44 a minute.

## What comes next
Vulcanus discovery research, faster robots, more plates (fast belts, steel furnaces), more coal drills, perhaps a flight of *Keel*.
