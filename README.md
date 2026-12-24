# Run 26, fast-ship

The fastest ship to the shattered planet. `NOTES.md` has the results and everything learned, `start/README.md` how to do the run again.

- `ship/`: the ship as a script (`ship.py` on the drawing board `hull.py`); `out/` its blueprints; `flown/` the version of attempts 2 to 9; `floor_maker/` a drawing that did not pay.
- `start/`: the pad, the kit, and the script that plays the run.
- `bench/`: the test benches (free items). `works.py` is the one that matters: `SHIPS=ship/out/ship.txt python bench/works.py 0.5,0.8 100 20 300` flies the ship at 50 % and 80 % of the last leg.
- `log/`: every real flight, a line for each half minute of game time.
