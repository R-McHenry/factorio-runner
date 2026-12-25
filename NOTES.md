# Run 06: trains from the start

One Factorio 2.1.28 Space Age run, played by robots and build commands, with no player character.
The job began 19:57 UTC on 24 December 2026. Rail is the base's main transport.

## How to read this
**Played** means it happened in the real game (`.game/main`). **Drawn** means it exists only as a plan or script.
Bench tests ran in a separate free game (`.game/survey`: everything researched, items free). Nothing from it entered the real run.

## Where it stands (played, game minute ~3240)
- **The Line**: one-way ring drawn as double track, eastbound y=55, westbound y=51, x -390 to x 430 (turning loops at both ends), stub stations
  every 32 tiles, 37 stops (8 are depots), 21 trains (engine, wagon, wagon, engine; one train to a stop). By rail: iron and copper ore, plates, steel, coal,
  crude, plastic, sulfur, and the west works' goods. Robots do the last stretch.
- **Iron**: two mines, 27 drills at x 291 and 40 drills on an 11 M field at (545,-70), and one smelter (x 105; the second at x 341 was razed at minute ~3060 and given up).
- **Copper**: one mine far west (-430..-395,217), 39 drills, and the smelter at x 169.
- **Coal**: a 4.3 M field at (395,-155), stub at x 325.
- **Oil**: seven southern pumpjacks with two speed modules each, two crude trains; home refineries on advanced processing with one heavy and four light crackers; west oil block.
- **Power**: 77 steam engines at (402,-200), fed by a belt from their own coal mine, and a second steam plant at home (-86,-20) whose coal comes by train (14 to 23 MW). Together ~37 to 54 MW.
  The far plant's mine and belt at (385..405,-165..-136) are what raids hit most: **still the weakest point**, but the home plant now keeps the base alive.
- **Works**: smelters, steel works (231,97), doubled to 48 furnaces, oil works (80..140,-26..5), red-green works (172..186,-20), blue works with labs (178..235,-45..0),
  west works (-130..-50,124..145), rocket silo (-112,172), parts pods at home (27..70,0..25).
- **Robots**: 223 logistic, about 210 construction. New construction robots go into the roboport at (40,30) through a requester chest and a hand.
- **Space**: *Keel* flew to Vulcanus and back (minutes ~1936 to ~1943) and makes space science over Nauvis; its iron and the pack store are used up (needs about 1000 plates a rocket).
- **Science at 3240**: about 18 a minute between raids, 0 whenever the ring stands still. Steel plate productivity is at 76 %.
- **Science at 2790**: about 45 packs a minute of red, green and blue, with purple going straight into the labs; yellow (300) and space (1000) wait in store. Between raids it falls to 0..24.
- **Science earlier**: 70 packs a minute of red, green, blue with purple or space from stock (seen at minutes 2134, 2206, 2208); purple and yellow are made at about 7 a minute each.
  Vulcanus and Fulgora discovered; mining productivity 3, physical damage 5, inserter capacity 4 done.
- **Defence**: the spidertron (nine shields) shells nests with explosive rockets; about 95 gun posts, about 70 lasers.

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
- **Went back to a save four times.** At minute ~883 the spidertron, left beside a nest, had died: back to minute 832. At minute 1427 a raid had taken
  52 drills and with them the coal of the power plant: back to minute 1385. All these stretches were played again differently; the lost ones do not count here.
- **A third time**: at minute 1789 the spidertron, hurt because no repair packs were left, led biters home, where its launchers are off, and died: back to minute 1755.
  Repair packs are made now, lasers stand round its place at home, and it goes out only at good health.
- **A fourth time**: at minute 2155 the spidertron died at the nest (-288,222): it stood still until it was at 1290 health, then waited for its robots before it left.
  Back to minute 2124. `s32_robots_fuel.siege` looks every second, steps back from crowds and leaves at 2000 health without waiting.
- **A fifth and a sixth time**: at minutes 3231 and 3230 the spidertron died walking home straight through the nest (28,195), 33 buildings. Back to minute 3219, then to 3221.
  `tf/spider.py` `go()` now lays its way round nests (`detour`), and `siege` and `retreat` use it.
- **Raids and blackouts that were played through, not reloaded**: minutes ~1994, ~2018, ~2162 and ~2214. Each time the steam plant lost its water pipe or its coal belt.
  The cause twice: the gun posts there were empty. `s33_cracking.rounds()` refills them now, `round33()` watches the plant and mends it.
- After the raids only 2 construction robots were left at home, and nothing said so: item requests just stood still. Count robots, not only requests.
- An engine out of coal on the ring stops every train behind it (minutes ~2060 and ~2188). Trains go for coal at under 12 pieces now, not under 3.
- `plant.power_ok()` said yes in a blackout: it asked whether machines are joined, not whether the engines turn. `watts()` reads what they gave.
- Works starved for hours of play because a train had been told to skip a good that was short at the time (copper for red science, iron for the west). Undo such orders.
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

- **One broken train stops the ring.** A train that lost a carriage goes to manual and holds its stop. `heal_trains()` runs in every cycle now: engine back, fuel in, depot for the one that waits.
- **An interrupt can freeze a train.** With the target of the fuel interrupt full, the depot interrupt does not fire (it was not allowed inside an interrupt). `fuel_rule()`:
  the fuel interrupt asks `specific_destination_not_full`, and the depot rule works inside it.
- The spidertron had no construction robots for hours while 348 lay in the roboport at (40,30), which got every new one first. A filtered hand can lift robots out of a roboport (`robots_out()`).
- A storage chest where a coal chest belonged: robots filled it with repair packs and magazines, and those jammed the coal lane of half a smelter.
- When a roboport falls, its chests leave the network without a word: "not to be had" was the only sign, with the spare roboport in one of them. Lifting the chest by construction robots freed it.
- After a recipe change the feeding hand may hold the old ingredient for ever: `remake()` changes the recipe and sets the hand again.
- Goods locked in a plain chest by a station come into the robot network by lifting the chest: 1,200 steel in under a minute of play.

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

- 1789..1925 iron mine enlarged, fast belts and steel furnaces in the smelters, Keel gets engines, turrets, wings.
- ~1936..1943 Keel to Vulcanus and back; it lost front parts for want of ammunition on the way home and was repaired.
- 2064..2080 construction robots again, train jam at the fuel stop cleared. 2090..2124 Line east, second iron mine and smelter.
- 2124..2155 played once and dropped. 2127..2141 five more boilers. 2150 Fulgora discovered. 2162 raid, blackout, far copper mine razed; both rebuilt by 2182.
- 2193..2204 four nests. 2214 raid, blackout to ~2219. 2230 home refineries on advanced processing; 2237 four light crackers; 2240 pumpjack modules.
- 2250..2330 second copper mine at (540,-142) with a stub at x 415; lasers round the far copper mine after a raid razed it; engine shop on lubricant; two more pods for
  purple and yellow science; the oil field rebuilt with guns (raids had taken four of seven pumpjacks). Gleba and Vulcanus discovered.
- ~2340, ~2350, ~2361 three blackouts of the steam plant (belt and pipe cut again). Then: second water pipe, four roboports in a row from the oil works to the plant,
  and a grid of its own for the plant's coal mine (`s36_robot_road.isolate`), so that a brownout can not starve its own drills.
- ~2385..2425 **both iron smelters dark for ~40 minutes** and nothing said so but the falling science. Two causes: a raid had taken the stop `Coal mine`, and ore trains
  held the platforms of full smelters, so the coal train never got in. Now a third coal train serves the iron smelters only, ore trains leave after 10 s without unloading,
  engines and fuel stop burn rocket fuel (1500 lay unused) and robots no longer take the smelter's coal.
- 2425..2432 nests (-268,221), (363,272), (108,284). 2438 two beacons at the oil wells (+30 % crude).
- 2445 raid on the plant's coal mine: 20 drills, 68 belts; 0 MW until ~2453. Restarted with 6 rocket fuel in each boiler, brought by the spidertron: far quicker than coal.
- 2456..2472 nests (215,-211), (47,-107), (-198,183). 2466 four more boilers on the west side: 54 MW by the numbers, not yet asked for in full.
- 2475 speed modules in the blue works' cable and circuit makers; the frame pod at (214,66) makes circuits for the robots, which had none for an hour of play.

- 2495..2620 oil field razed and rebuilt with lasers; a home steam plant begun; iron smelter 2 razed (~2620) and rebuilt with a ring of guns. Science 48 a minute at ~2620.
- ~2573 blackout: one big pole (339,-165) lost, and the plant hung on it alone. A second link stands now.
- ~2595, ~2675 west works and home steam plant razed in part; rebuilt with lasers.
- 2590..2650 stop `Home goods` (267,9) with three crude tanks, because `Oil works` had more trains than time; it takes plastic, processors and low density structures home.
- 2650..2720 steel works doubled; fourth coal train; two trains that had lost an engine stood in manual mode and blocked stops: `mend_trains()` puts the engine back.
- 2445, 2712, 2735, 2772 the far plant's belt, drills or boilers cut by raids, mended each time by the spidertron with rocket fuel for a warm start.
- 2425..2768 about 20 nests cleared. Researched since 2376: laser damage 4, research laser 3, inserter capacity 5, military 4, logistics 3, automation 3, quality and efficiency modules.

- 2790..2830 `s41_coal_swap.py`: the row of drills at y=-153.5 turned round to feed the coal trains, seven new drills further south for the plant: coal 720 to 1130 a minute.
  At every smelter stop the coal of the first wagon had gone into the engines' fuel chest and stayed there (2,000 to 7,000 lay idle while half the furnaces were dark):
  a hand and a short belt loop now bring it to the furnaces. A second iron train for the steel works.
- 2830..2870 four nests; 18 purple packs a minute straight into the labs, efficiency and quality modules 2 from the space packs in store.
- **2880..2930 the whole railway stood still**: `Coal 2` lost its engine to a raid on the stop `Coal mine`, the next train waited for that stop out on the ring, and all 22 trains stood.
  After the repair it jammed a second time: trains that wanted fuel while the fuel stop was taken froze on the stop they were on. See "What failed".
- 2950..3010 heavy raids (evolution 0.83, medium and big biters): iron smelter 2 razed twice, the steel train cut in two at the blue works, rails gone at `Home goods`; at home four refineries,
  the acid plant and the roboport at (50,-16). Science 0 for about 90 minutes of play. All rebuilt by ~3035 except smelter 2, given up at ~3060 (iron is plentiful without it).
- 3035..3080 science 4 to 18 a minute; 18 lasers more at home north and round the plant; nests (78,-113), (-245,184), (97,-106), (113,-133) cleared.

- 3085 pipe at the oil field mended (a gap of four had stopped all crude for ~40 minutes; the only sign was `s30` at the refineries). 3105..3155 four drills more on stone (38 to 195 a minute:
  rails for purple science wait for stone), nests (-177,176), (-253,146), (630,-123), (422,192) cleared, 12 lasers round the blue works.
- 3175 the plastic train, lost unnoticed at ~2990, built again: 16,000 plastic lay at its stop. 3195 a train without fuel on the ring stopped everything once more; robots now refuel low engines
  each cycle from coal that `free_coal()` takes out of a full smelter chest.
- 3219..3232 played twice and dropped twice, see "What failed". 3219..3236 the stop `Home goods` set again (razed without a ghost), nests (-231,165) and (28,195) cleared.

## What comes next
1. **Defence first.** Evolution is over 0.83 and every raid now razes something. Laser damage 5 needs military packs (they wait for grenades, that is for coal in the robots' store: `free_coal`).
   A laser pair at every train stop, and a watch on stops and trains (`heal_trains`, `rails_first`, `home_goods_stop` in `s41_coal_swap.py`).
2. A second iron train for the steel works (`steel_iron_two`), whose furnaces stand idle half the time; the old one was lost at ~3120.
3. Rocket fuel: the west refineries have had no crude since ~2990, so the store is empty and trains run on what they carry.
4. More circuits for blue science; the copper mine at (540,-150) is only half rebuilt.

`cycle_run.py` is the script that was run again and again at the end: one round of repairs, guns, nests and research, then the state of the base.

## Minutes 3240 to 3343 (played)

- Until about minute 3324: 53.6 MW, circuits about 450/min, purple packs 10-29/min, science
  11-29/min. Finished: laser damage 5, laser speed 5, steel plate productivity, quality and
  efficiency modules 2, small techs. Laser damage 6 stood at about 80 %.
- Iron queue at the smelter; brick pod at (150,35), after 17,900 bricks had been used up and a
  first pod at (25,62) turned out to lie outside robot reach and was taken down.
- The spidertron died twice walking through the nest at (28,195). Both times play went back to
  an earlier save (minutes 3219 and 3221). `spider.go` now walks round nests.
- **Minute about 3330: total blackout, 0 MW.** Raids hit the far plant and the home steam plant
  within the same 15 minutes. Without power there are no lasers, no charging and no robots.
  Lesson: the two plants needed gun turrets or a separate small grid, not only lasers.
- Black start: `scavenge()` lets the spidertron's own robots take chests and spare parts apart,
  since they run without the grid. With those parts the far plant is being mended.
- Save "auto" is minute 3339, inside the blackout.
- Minute 3346: far plant relit (21 boilers), home reconnected. Then the standard cycle was run,
  which took the spidertron west; a raid flattened the mine by minute 3366 and the cycle saved
  "auto" over the good state. Lesson: numbered saves, and the spidertron stays by the plant.
- Minute 3377: second black start stands. Water runs through the boilers, so one missing boiler
  dries every boiler behind it; five were moved from the tails into the gaps. Coal came from the
  coal station's chests at (327,-157). The mine keeps a grid of its own (`isolate`), so a
  brownout at home cannot stop the drills. 24 boilers burning, roboports charging. Save "relit2".
- Tried on the way: loading "auto" at 3366, which was already the dark state. No game time gained.
- Minute 3384: base on full power again (demand 17-25 MW, supply about 40). 19 gun turrets at the
  plant loaded with piercing rounds; the raiding group of 18 at (593,-135) and most of its nest
  at (612,-143) killed. Saves "relit3" to "relit5".
- Minute 3386: the ring stood still because a raid had taken the "Steel works" stop and no spare
  was in store: steel trains filled the depots, and trains without a depot parked on the main
  line. The stop of the given-up iron smelter was moved there, "Old coal mine" became a ninth
  working depot, five trains were sent to their stops by hand (`send`). All trains move again.
