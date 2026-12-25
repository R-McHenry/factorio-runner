# Where the toolkit got in the way
- `sim play` resumes from the last checkpoint with the same beginning, also when the save a plan starts `from` has been made anew: use `--fresh` then.
- Nothing in the record says where a thing was lost; `lua/watch.lua` counts it.
- An `on` rule or wait on `made lab >= 1` never fired though labs were built from machines (looked like a resumed checkpoint; not followed up).
- The kickoff gives robots but leaves "ghosts on death" off, so nothing is rebuilt; no page says so.
- A recipe changed by `recipe` leaves the feeding hand with the old item in it: silent stall.
- **Killing a play spoils the save it started from.** A `sim play` killed from outside leaves the planner's game to save itself over the save it had loaded: `h145` (tick 378000) was at tick 386204 afterwards, and the next `--fresh` play began from that without a word. Stop with `fk sim stop`, or remake the save by its own plan.
- `game --file X.lua` with no words after it leaves `ARGS` nil, so a script that reads `ARGS.kv` fails until it is given some word (`low=1500`). An empty `ARGS` would be kinder.
