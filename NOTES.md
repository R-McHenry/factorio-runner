# Run 26, fast-ship: the fastest ship to the shattered planet

Started 2026-12-24 19:57 UTC. **BENCH** = private test game with free items. **REAL** = the run's own game (`.game/main`).

## Where it stands
- **REAL attempt 1** (`log/real1.txt`): whole ship at 26 min of game time, left Nauvis at 37 min, last leg from about 55 min at 250 km/s,
  **wrecked at 12.3 % of the last leg** (spare foundries and a reactor used up, rounds ran dry). Its folder is `.game/real1`.
- **REAL attempt 2** (`.game/main`, `log/real2.txt`, `log/real2b.txt`): from an empty map again, not from a save. Floor whole at tick 34,225, ship and stores full at
  tick 301,345 (84 min; much of it was waiting for a full hold of spares), left at once, last leg from about tick 335,000 at 300 km/s, from 25 % on at full throttle (336 km/s).
  **Lost at 39.7 % of the last leg** (tick ~640,000): spare walls ran out near 30 %, after that spare floor (1427 -> 0 within 10 % of the way). Guns, works and power were sound to the end.
- **REAL attempt 3** (`.game/real3`, `log/real3.txt`): 16 silos had the ship whole at tick 81,745 (22.7 min; 8 silos: 53 min), but it left with empty tanks and drifted. Stopped.
- (`.game/real4` first try: the kit did not fit its chests; void. Second try, **attempt 4**, `log/real4*.txt`: left at tick 186,145 with 4000 walls, 3900 floor, 120 railguns to spare;
  at full throttle it burned its 380 carbon in 170 s, the inner legs have few carbon rocks, and it drifted back to Aquilo. Stopped.)
- **REAL attempt 5** (`.game/real5`, `log/real5.txt`): from an empty map, as attempt 4 with 3000 carbon aboard. Running.
- BENCH: the same ship put at 95 % of the last leg at full throttle (337 km/s) arrived at the shattered planet; so did one from 97 %.
- Real means: the kit (`start/kit.lua`) gave research and a counted stock once. After that robots built the pad, silos lifted everything, the platform's hub
  built the ship from ghosts. The script only did what a player does by hand: paste, order goods, wire the pumps, put coolant barrels in, set the route, save.
- What the first real flight taught: (1) ordering more than the bare hub can hold stops all launches, so order nothing before the bays stand;
  (2) an oxidizer pipe touched a fuel pipe at the first thruster and mixed the lines (drawing corrected, real ship repaired by taking four pipes out and flushing);
  (3) more sulfur sent up than the works' limit jams the carbon crusher, so the ship reached the edge with empty rocket stores.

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
- REAL: harm is per rock met, not per second, so slower is not safer. In the first 25 % of the last leg the ship used about 500 of 1427 spare floor tiles, 150 of 300 spare walls, 600 of 3000 repair packs.
- REAL: launchers use every rocket the works make (29/s); 4 to 20 of them stand empty at any time.
- Fusion sets lose coolant whenever a part of them is hit; a player's order for barrels and cells puts it back (`start/tend.lua`, requests filled by the hub).
