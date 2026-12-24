# Run 09, spaghetti

No master plan. One design, `noodle.fk`, only ever gets longer: each "day" (`days/NN.*`) drops machines where there is room and the router
threads their strands through what already stands. Nothing old is moved to make space.

## How it is made
- `days/NN.fk|py`: what each day adds. `more NET: a -> b` lines add ends to a net that several days share. `write.py` joins them into `noodle.fk`.
- `grow.py`: compiles the noodle from the last day's layout (`out/sNN.fkp`), strand after strand; `make_sNN.py` one day; `--keep` retries only what failed.
- `plan_sNN.py` writes `sNN.plan` (bench changes come from `hop.py`). Play: `python -m fk sim play sNN.plan --folder ../.game/main` in order, s01 on.
- `lua/limit.lua`: sets a hand's stock limit, as a player does in its window.

## Real game (robots, kit only, nothing created)
| save | game time | what stands |
|---|---|---|
| s01 | 0h12 | kit reactor, 10 burner drills, 3 benches, lab; automation known |
| s02 | 0h35 | 5 benches made 12 drills, 14 assemblers, 80 hands, 300 belts |
| s03 | 0h45 | 11 electric drills, second iron and copper rows, first knot (belts, hands, assemblers, drills) |

## Learned
- Ask nothing of an old strand that a new one can do: new ore to new furnaces is a net of its own.
- Two nets on one furnace belt (ore, coal) must be routed together.
- Poles are not in the design: they are carried from the last layout by hand.
