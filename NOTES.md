# Run 07, train-design

**The point of this run:** one kind of cargo train that can carry anything. Every pickup stop is called `Load`, every train has the
same two-line schedule plus one wildcard interrupt, and the stations tell each other over radars what they want.

## Works on a free bench (`lab/bench.sh 8m`, items given for free)
- `railkit.py`: lane, layby (k tracks beside a lane), loop (turnaround), tee (three-way junction), station (load / drop), one schedule.
- Three trains, two Load and two Drop stops (iron ore, coal), a depot of three: both Drops filled to exactly two trainloads, then all
  trains waited in the depot because nothing was wanted any more. No train ever stood loaded with something nobody wanted.
- Rail geometry is measured (`lab/railtable.lua` -> `lab/railtable.json`), `checks.py` finds overlaps before the game does.

## Real run (`.game/main`, from the kit, ghosts and robots only)
- Not started yet.
