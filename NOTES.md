# Run 16: no biters

The point of this run: an economy with nothing to defend. Same ground and kit as the standard map; no nests, no guns, so all effort goes
into growth and into going far (silo, space, planets).

## Start
`python challenge/start.py .game/main` (standard map and seed, `enemy-base` size 0). Checked in the game: 0 enemies.
Then `python challenge/build.py` draws all layouts into `out/`, and the plans run in order: p01, p02, p03, ... each `from` the last one's save
(`fk sim play challenge/p01.plan --folder .game/main`). `plans/*.plan` are the sources with a shorthand (`swap R1 W job`), expanded by build.py.

## The idea
- Robots feed the mall: an asking chest with an assembler on each side, each giving into a store chest 6 cells on (`site`). Ten asking chests in the kit.
- `swap` turns a side of an asking chest over to another product: hands and machine out, new ones in, so nothing is left in a hand.
- Smelting: ore on one lane, coal on the other, 8 furnaces a cell of 9 rows (`smelter`).
