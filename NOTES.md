# Run 13: city blocks

A rail city-block megabase, played by robots and build commands alone (no character, no items made by script).
`fk` starts and steps the game; the drawing is this folder's own Python (`lib/`), pasted as ghosts that robots fill.

## Start
- `start.py`: seed 1, rail-world preset, **cliffs off, water and trees half**, enemy expansion off, slower evolution over time, **nests left on**.
  Changed because a city grid needs flat dry ground. Seed 1 is the best of eight looked at.
- Space Age on, Nauvis. Starter kit from the toolkit.
- Benches (`lib/bench.py`, surface `flat` of `.game/raillab`) are **free**: ghosts are revived there from nothing. Nothing of that is in the real game.

## Two halves
1. **Seed base** (`seed/s01 .. s24`, run in order): robots, circuits, red/green/blue packs, near spawn.
2. **City** (`city.py`, `blocks.py`, `lib/busblock.py`, `lib/grid.py`): one-way streets every 96 tiles from x=137, y=-95; one block, one job;
   trains of one locomotive and two wagons.

