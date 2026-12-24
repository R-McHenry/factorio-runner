# Where the toolkit got in the way
- `sim play` resumes from the last checkpoint with the same beginning, also when the save a plan starts `from` has been made anew: use `--fresh` then.
- Nothing in the record says where a thing was lost; `lua/watch.lua` counts it.
- An `on` rule or wait on `made lab >= 1` never fired though labs were built from machines (looked like a resumed checkpoint; not followed up).
- The kickoff gives robots but leaves "ghosts on death" off, so nothing is rebuilt; no page says so.
- A recipe changed by `recipe` leaves the feeding hand with the old item in it: silent stall.
