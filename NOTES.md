# Run 26, fast-ship: the fastest ship to the shattered planet

Started 2026-12-24 19:57 UTC. **BENCH** = private test game with free items. **REAL** = the run's own game (`.game/main`).

## Where it stands
- Bench only so far. No real run yet. The ship is being drawn in `ship/ship.py`.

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
