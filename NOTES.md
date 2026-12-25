# Run 26, fast-ship: the fastest ship to the shattered planet

Started 2026-12-24 19:57 UTC. **BENCH** = private test game with free items. **REAL** = the run's own game (`.game/main`).

## RESULT (what a real game did)
**The ship reached the shattered planet** in REAL attempt 18 (`.game/real18`, every half minute of it in `log/real18.txt`), in one unbroken run from an empty map, no save loaded.

| | game tick | from the empty map |
|---|---|---|
| ship whole and loaded, leaves Nauvis | ~150,000 | 42 min |
| solar system edge, last leg begins | ~186,000 | 52 min |
| arrives at the shattered planet | ~987,500 | **4 h 34 min** |

Nauvis to the shattered planet: **3 h 53 min**. The last leg (4,000,000 km) took 3 h 43 min, 300 km/s on average: 331 to half way, 300 to 70 %, 270 to 80 %, 250 to the end.
It arrived whole, with 1090 floor tiles, 281 walls, 87 collectors, 81 railguns and 492 repair packs left. 3583 tiles, 9 thrusters, two fusion sets, 18 railguns, 20 launchers; all ammunition and fuel made on the way.

**What was given, not earned:** the start. The kit (`start/kit.lua`) holds a one-time counted stock (681 rockets' worth of finished parts and ore) and all research, with the infinite levels chosen by me:
explosives 25, physical damage 25, laser 13, railgun damage 1, railgun speed 8. So the time counts building, launching and flying, not a factory or science. The parts are of legendary quality. With explosives and physical at 16 the furthest ship got to 51.6 % (61.5 % from a loaded save), but those ships also carried too few spare collectors, so the levels alone are not proven necessary.
It was the eighteenth attempt; the other real ones failed and are listed below.
From then on nothing was created by script: robots built the pad, silos lifted the goods, the hub built and mended the ship. The script did a player's hand work: pasting, ordering, wiring, setting limits and speed, calling for fuel cells and coolant.

## Where it stands
- **REAL attempt 1** (`log/real1.txt`): whole ship at 26 min of game time, left Nauvis at 37 min, last leg from about 55 min at 250 km/s,
  **wrecked at 12.3 % of the last leg** (spare foundries and a reactor used up, rounds ran dry). Its folder is `.game/real1`.
- **REAL attempt 2** (`.game/main`, `log/real2.txt`, `log/real2b.txt`): from an empty map again, not from a save. Floor whole at tick 34,225, ship and stores full at
  tick 301,345 (84 min; much of it was waiting for a full hold of spares), left at once, last leg from about tick 335,000 at 300 km/s, from 25 % on at full throttle (336 km/s).
  **Lost at 39.7 % of the last leg** (tick ~640,000): spare walls ran out near 30 %, after that spare floor (1427 -> 0 within 10 % of the way). Guns, works and power were sound to the end.
- **REAL attempt 3** (`.game/real3`, `log/real3.txt`): 16 silos had the ship whole at tick 81,745 (22.7 min; 8 silos: 53 min), but it left with empty tanks and drifted. Stopped.
- (`.game/real4` first try: the kit did not fit its chests; void. Second try, **attempt 4**, `log/real4*.txt`: left at tick 186,145 with 4000 walls, 3900 floor, 120 railguns to spare;
  at full throttle it burned its 380 carbon in 170 s, the inner legs have few carbon rocks, and it drifted back to Aquilo. Stopped.)
- **REAL attempt 5** (`.game/real5`, `log/real5.txt`): as attempt 4 with 1050 carbon aboard. The rocket works ate the carbon on the inner legs (370 in 30 s), engines starved, drifted back to Aquilo. Stopped.
- **REAL attempt 6** (`.game/real6`, `log/real6*.txt`): rocket making switched off on the inner legs, 250 km/s there. Left at tick ~205,000, last leg reached at tick ~270,000 (75 min) with full tanks.
  **Lost at 13.8 % at 337 km/s**, my mistake: the carbon and sulfur limits stood at 2500, the hub filled up, finished rounds and magazines could not come in, the guns ran dry with 3800 floor unused.
- **REAL attempts 7 and 8** (`log/real7.txt`, `log/real8.txt`): the hub was packed to the last slot, no iron ore got aboard, so no oxidizer on the inner legs; both drifted back. Stopped.
- **REAL attempt 9** (`.game/real9`, `log/real9.txt`, `log/real9b.txt`): lighter load, 432 iron and 1050 carbon aboard, rockets held at 1000 on the pad. The first departure order was swallowed
  (state "no schedule") and ~290,000 ticks passed on the pad for nothing until it was told to go to the station by name (tick 476,245). Inner legs flown at 250 without a stop, last leg from tick ~512,000.
  Speed by distance: 300 to 15 %, 250 to 40 %, 210 after. At 190 to 210 km/s past half way the carbon ran out (chunks come in as density times speed), rounds and rockets stopped,
  **lost at 51.6 % of the last leg** (`log/real9b.txt`). Loaded again from its save at 48 % with a fourth carbonic collector put in by hand (`start/carbon4a.lua`, `carbon4b.lua`): **lost at 61.5 %** (`log/real9d.txt`; a first go from the same save, `real9c.txt`, 55.7 %).
- **REAL attempt 10**: the same again beside it; out of iron on the inner legs, drifted. Stopped at tick ~326,000.
- **REAL attempt 11** (`.game/real11`, `log/real11*.txt`): empty map, fourth carbonic collector drawn in. Left at about tick 150,000 (42 min), last leg from tick ~204,000 (57 min), **lost at 41.4 %**
  (tick 601,945): a hit on the ore side stopped carbon and iron together, rounds were gone within 30 s.
- BENCH: the same ship put at 95 % of the last leg at full throttle (337 km/s) arrived at the shattered planet; so did one from 97 %.
- Real means: the kit (`start/kit.lua`) gave research and a counted stock once. After that robots built the pad, silos lifted everything, the platform's hub
  built the ship from ghosts. The script only did what a player does by hand: paste, order goods, wire the pumps, put coolant barrels in, set the route, save.
- What the first real flight taught: (1) ordering more than the bare hub can hold stops all launches, so order nothing before the bays stand;
  (2) an oxidizer pipe touched a fuel pipe at the first thruster and mixed the lines (drawing corrected, real ship repaired by taking four pipes out and flushing);
  (3) more sulfur sent up than the works' limit jams the carbon crusher, so the ship reached the edge with empty rocket stores.
- **REAL attempt 12** (`.game/real12`, `log/real12.txt`): empty map, sixth round assembler and its own cable foundry, research as before (explosives and physical 16). Last leg from tick ~223,000 (62 min). **Lost at 46.2 %** (tick ~680,000): **the spare asteroid collectors were used up** (24 of them), the five at the west edge died one after another, the works starved.
- **REAL attempt 13** (`.game/real13`, `log/real13.txt`, `log/real13b.txt`): the same ship, but **the start was changed once more: explosives and physical damage 25 instead of 16** (`start/know25.json`). 331 km/s to 30 %, 290 to 55 %, 250, 225 from 80 %. **Lost at 85.3 % of the last leg** (tick ~1,131,000, 5 h 14 min of game time): the 24 spare collectors were gone, while 1746 floor, 559 walls and 167 railguns were still in store.
- **REAL attempt 14** (`.game/real14`): as 13, faster profile; stopped by me at 7 % to go again with more collectors.
- **REAL attempts 15 and 16**: the same with 120 and 100 spare collectors; the hub was full to the last slot (191 barrels left over, 800 sulfur), no iron aboard, drifted. Stopped.
- **REAL attempt 17** (`.game/real17`, `log/real17.txt`): the load put right. Left at tick ~147,000 (41 min), last leg from ~182,000 (51 min), full throttle.
  **Lost at 21.9 %, my mistake**: I lowered the sulfur limit to 600 with 1000 in store. The crusher that gives both then stands still until sulfur is used, sulfur is only used with coal, coal needs carbon: a deadlock. It had lost next to nothing until then.
- **REAL attempt 18** (`.game/real18`, `log/real18.txt`): **ARRIVED**, see the result above.
- **REAL attempt 19** (`.game/real19`, `log/real19.txt`): the same load, slower (290 from 30 %, 250 from 55 %, 235 from 80 %). **Lost at 92.4 %**: spare stack hands used up, the works lost their arms one by one.
- **REAL attempts 20 to 23**: never left the pad. My edit of the spares also changed the "how many fit one rocket" number of the stack hands to 120, and a silo waits for ever for a load that does not fit. About ten minutes of the job lost.
- **REAL attempts 24 and 25** (`log/real24.txt`, `log/real25.txt`): 120 spare stack hands, last leg from tick ~176,000 (49 min). 24 flies full throttle to 60 %, 320 to 80 %, 300 to the end; 25 full throttle all the way. The same game to the tick until 60 %, and it never got there: **both lost at 58.9 %** at 331 km/s (between 46 % and 53 % alone 1400 floor and 300 walls went).
- **REAL attempt 26** (`log/real26.txt`): full throttle to 40 %, 300 to 75 %, 280 to 85 %, 270 to the end. Flying.
- Speed of both is steered by hand (by script, every 30 s of game time) through the pumps' circuit limit, `real.py fly`.

## The plan
1. Find by bench what a fast hull needs on the 4,000,000 km from the solar system edge to the shattered planet.
2. Draw one ship that makes its own rounds, rockets, magazines, fuel and oxidizer from asteroids on the way.
3. Real run: standard map, but the start is changed (the brief allows it where the start is otherwise impossible): the research and a
   counted stock of parts are given ONCE at the start. From then on silos, robots and the ship do everything, nothing by script.

## Facts measured (game 2.1.28, all BENCH)
- Weight is only floor (200 kg a tile) and the hub (40 t): guns, engines, belts and cargo weigh nothing. Drag is `90 v^2 (weight/200kg)^0.8`.
  A legendary thruster pushes 2.5 times a normal one at 2.5 times the fluid (300/s of each at full).
- Thrusters pack edge to edge if every second one stands two rows lower; `engine_block` in `bench/rigs.py` pipes them.
- On the last leg only huge asteroids spawn, 77 tiles ahead, in a strip 48 wider than the ship each side. Flux grows with speed and with the way:
  0.08/s a tile of width at 2 %, 1.7/s at 95 %, both at 827 km/s. Near the end nine in ten are promethium (double health).
- One railgun round runs 50 tiles through everything in line. Railgun damage 1 is needed to kill a huge promethium in one shot.
- **Railguns must be told to shoot at huge and big only.** Same hull, 98 % of the way, 477 km/s: 90 s with all 23 railguns, against 70 to 80 s and a wreck.
- Explosive rockets clear the debris (medium and small); magazines alone do not. One launcher row holds about 370 km/s, two rows about 480.
- Piercing magazines do as well as uranium at bullet damage 13.
- Collectors: a legendary one fills its 64 slots in under 10 s, also in the pocket behind the bow. The front row of a collector must stand over empty space.
- Bench fault to remember: an infinity chest takes no impact damage and kills every huge asteroid that touches it. All runs before that was found are void.

### Second round (hull and works)
- What tears a hull open is *big* asteroids drifting in from beside the ship, 34 tiles out at the height of the hub. A railgun turns only 36 degrees either way.
  One railgun firing aft along each flank and one firing sideways, with a launcher at each bow corner, took the hull from 100-200 s to 500-1000 s.
- Lasers are useless (medium asteroids resist 89 %). Launchers always fire flat out, about 38 rockets/s for 20; railguns about 13 rounds/s.
- 250 km/s and below behave alike; 350 dies sooner in the second half of the way.
- **The hub never lays a floor tile that would close a ring round empty space.** Not chunks, not stale ghosts, not a reload: exactly this, tested tile by tile.
  A hull with holes inside therefore can not be mended there, and could not have been built from ghosts at all. `Hull.fill` now fills every hole
  (about 510 tiles), and the crushers' waste goes overboard at the edge through a tunnel instead of into holes.
- Fluids do not pass through a machine in 2.1. Stack hands wait for a full hand of one thing, so mixed belts want bulk hands. Hands do not reach cargo bays, and bays snap to a grid of two.
- One reactor with four generators gives about 250 MW; the ship draws 260 to 305, so it has two sets.
- Repair packs matter: 200 are gone in about 700 s. 1000 are loaded now.

### Third round (feeding the guns)
- Railguns running dry kills the ship within a minute. Rounds were capped twice: by one belt lane of cable (120/s; two hands now add cable further on), then by the five assemblers (13/s).
  18 railguns fire 12.6/s, 20 fire 14/s, so two front ones were taken out.
- A store that stands at exactly its limit moved neither the "less than" hand nor the "more than" hand and jammed the crusher.
- Above 300 km/s the guns eat 17 to 27 magazines/s: two magazine assemblers.
- Outriggers beyond the bow's shade are shot away and eat the spare parts. The foundries at the starboard edge are the next weak spot.
- 250 km/s at 80 % of the way: more than 700 s unhurt. 300 to 350 km/s: lost after 100 to 600 s.
- The plants wake from four solar panels and about 100 barrels of coolant.

### Fourth round (what the real flights and the long benches say)
- Research given once at the start: physical and explosive damage 16, laser 13, railgun damage 1, railgun speed 8 (`start/know.json`). It is a chosen, strong level, not one earned in the run.
- Walls along the engines' flanks and gun-less stern beat everything else there. BENCH, both at full throttle: hand-fed gun turrets instead of walls ran dry and were lost within 50 s.
- 13 engines (BENCH): the ship came to a stop (reported speed -10) within 300 s; not looked into. 9 engines give 337 km/s.
- Nine engines at full throttle draw no more fuel than the works make, for at least 500 s (BENCH).
- REAL: in the first 25 % of the last leg the ship used about 500 of 1427 spare floor tiles, 150 of 300 spare walls, 600 of 3000 repair packs.
- REAL: launchers use every rocket the works make (29/s); 4 to 20 of them stand empty at any time.
- Fusion sets lose coolant whenever a part of them is hit; a player's order for barrels and cells puts it back (`start/tend.lua`, requests filled by the hub).

### Fifth round: speed is a question of ammunition
- The works make a fixed amount a second (31 rockets, 13 rounds). Above about 250 km/s in the second half the launchers want more (38), the stores empty, and then breaches follow, each eating hundreds of parts.
- BENCH, floor tiles lost per 100 s after the stores were empty: 337 km/s: 50 to 1200; 250 km/s at 50 % and 80 %: 10 to 30; 200 km/s at 80 % and 95 %: 5 to 25. This corrects "slower is not safer" in the fourth round.
- Spares for a whole crossing at 250 km/s, counted from that: about 2500 floor, 500 walls, 160 railguns, 3300 repair packs. All of it fits the hub.
- Drawn and flown on the BENCH only: a floor maker (`ship/floor_maker`), an assembler making floor from the works' steel and cable. The steel foundry has none to spare, so it made nearly nothing and slowed the rounds.
- 16 silos send the whole ship and its spares up in about 25 min; 8 take 53.

### Sixth round: why the real ships die
- Always the same end: some hit stops part of the works for half a minute, rounds reach 0, the rails fall silent, the hull goes within a minute. 18 rails fire 12.7 rounds/s, five assemblers made 12.9: nothing to recover with.
- Steel and cable foundries stand at "full output", all round and rocket assemblers work without pause: assemblers are the limit, not ore. The explosives' single belt lane (120/s) is the next one.
- Speed has a lower limit too: rocks are the works' food. At 50 % of the way 210 km/s starved the carbon line with three carbonic collectors.
- Four middle launchers taken out so that the corner ones get rockets: no better (BENCH, 250 km/s at 60 %: 1100 floor lost in 1000 s against 450).
- `ship/ship.py` now has a sixth round assembler and four carbonic collectors.
- With the sixth assembler rounds stand at 450 to 640 in store instead of 0 to 300 (BENCH and REAL).
- BENCH with research 25 at 300 km/s: 95 % **arrived** at the shattered planet with 3312 of 3500 floor left; 50 % sound after 1400 s; 80 % lost all front rails at once after 800 s, with full stores.
- Inner legs: rocket making must be switched off entirely, not only limited; with an empty store even a limit of 100 eats all the carbon and the engines starve (REAL attempts 12 and 13).
- **The spare that ran out was the asteroid collector.** Attempts 12 for certain (the log names the missing parts), and by the same signs (carbon and iron to 0 together, a few parts that never came back) 9 and 11. About 24 are gone by 46 % at 200 km/s.
- REAL, spare floor used per 1 % of the last leg: 331 km/s before 33 %: 4; 331 between 46 % and 53 %: about 220; 300 between 54 % and 67 %: 26; 250 to 270 after 73 %: 22. Full throttle pays only in the first 40 to 45 %.
