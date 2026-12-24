# Run 09, spaghetti

No master plan. One design, `noodle.fk`, only ever gets longer: each "day" (`days/NN.*`) drops machines where there is room and the router
threads their strands through what already stands. Nothing old is moved to make space.

## How it is made
- `days/NN.fk|py`: what each day adds. `more NET: a -> b` lines add ends to a net that several days share. `write.py` joins them into `noodle.fk`.
- `grow.py`: compiles the noodle from the last day's layout (`out/sNN.fkp`), strand after strand; `make_sNN.py` one day; `--keep` retries only what failed.
- `plan_sNN.py` writes `sNN.plan` (bench changes come from `hop.py`). Play: `python -m fk sim play sNN.plan --folder ../.game/main` in order, s01 on.
- `lua/limit.lua`: sets a hand's stock limit, as a player does in its window.

## Real game (robots, kit only, nothing created)
Every row was played by a headless game, each step from the save of the one before.

| save | game time | what stands |
|---|---|---|
| s01 | 0h12 | kit reactor, 10 burner drills, 3 benches, lab; automation known |
| s02 | 0h35 | 5 benches made 12 drills, 14 assemblers, 80 hands, 300 belts |
| s03 | 0h45 | 11 electric drills, second iron and copper rows, first knot (belts, hands, assemblers, drills) |
| s04x | 1h35 | green science, first steel; labs still short |
| s05x | 2h29 | 9 labs, fourth iron row, bricks, knots kc kd ke (pipes, poles, guns, plants, refineries) |
| s06x | 3h29 | oil, plastic, sulfur, engines, red circuits |
| s07x | 4h09 | fifth iron row, more circuits, 8 more labs; blue science from 3h45 |
| s08x | 4h59 | advanced oil, lubricant, acid, 2 makers each of electric engines and blue circuits, 32 turrets; nothing wanting |
| s08w | 6h59 | two hours of study: 40 technologies, 15 packs of each colour a minute |
| s09a | 7h06 | sixth iron row, second steel row, fourth copper row, structures, rocket fuel, concrete |
| s10a | 7h53 | rocket silo known at 7h56, landing pad pasted at 8h08 |

| s10d | 8h41 | the pipes cleared of crude, structures and rocket fuel in store |
| s11a | 8h51 | the west field: 16 drills, two iron rows of 12, three ports out to it; two more makers of blue circuits |
| silo | 10h17 | the rocket silo, made by a bench out of what robots brought; the pad stands |
| s12a | 10h36 | the far east mine, ordered (32 drills, three furnace rows, a steel row); robots still at it at 11h |

The makers of `s09`/`s10` hung for 40 minutes of game time on four faults of mine (see Learned: reach, shore, crude, strays).
Day 12 was played twice: the first paste was refused whole (the ground out there was not generated) after 425 pieces had been taken up.

## Drawn only
- `station.fk` (`make_station.py`): the space science station, 45 pieces on 271 tiles. Compiles clean, not flown.
- `days/12.fk`, `days/13.fk`: copper from the north (16 drills, 26 furnaces); batteries, four more rocket fuel makers. Judged whole, not played.

## Borrowed
- The ground beyond my own chunks (`ground12.txt`) comes from keystone's survey of the same map. The station's cells (crusher, maker, collector round a hub) are the toolkit's
  `spine/lantern.fk`; where they stand is mine.

## Learned
- Ask nothing of an old strand that a new one can do: new ore to new furnaces is a net of its own.
- Two nets on one furnace belt (ore, coal) must be routed together; two packs on one lab belt too.
- Poles are not in the design: they are carried from the last layout by hand.
- A paste over a standing belt does not empty it. A belt that changes its net keeps the old items and stops the new strand; a pipe keeps its old fluid (sixteen water pipes full of
  crude stopped every refinery three hours later). `grow.py` now orders out whatever changes its net, before the paste.
- A paste puts every hand's stock limit back to the drawing's: `common.py` LIM goes after each one, or a wait on "have 112 undergrounds" never ends at a shelf of 100.
- A roboport builds 55 cells away and not one more; `grow.py` keeps strands inside that.
- A pump one cell out in the lake is refused without a ghost and without a word.
- `when built X` with one piece that can never stand makes the play crawl: it looks again every tick.
- Two compiles at once write the same files. One at a time.
- The home iron (280k) was gone at 9 hours: look at `lua/ore.lua` before the rows starve, not after.
- Long straight belts are drawn by hand as a module (`east.fk`, `north.fk`); the router gets the tangled ends.
- Paste with `force` where no one has been.
- Steel lying on a belt is steel: four hundred plates lifted off a full belt broke a lock in which every bench wanted fifty.
