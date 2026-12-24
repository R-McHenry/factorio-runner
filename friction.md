# Where the toolkit got in the way

- **Red wires of a paste between a standing piece and a ghost are not made**, and nothing says so. The reactor's gate and the ring's gate both looked right and did nothing. Way round: `wire` lines in the plan after `when built`.
- **A paste that lists a piece standing on something else orders the something down** (a pole under the rocket silo: the silo went into store, no line in the play's log; only the record's `ordered` tells).
- **A refused piece is no ghost**: `built` is then true, and nothing in the log shows it. Findings are in the record (`.jsonl`) only.
- `when built X` does not say which item is missing while it waits; `fk alerts` does.
- A plan that waits for ever looks the same as one that waits for good reason: no line names the condition it hangs on.
- A turned recycler was refused with a message about its place, not about the turned origin cell. `Lay.tl` in lib.py places a turned piece by its top left cell.
- The even grid of the landing pad is not known to the toolkit: the paste lands a tile beside the drawing.
- `game --file` lines in a plan do not print what the script printed.
- This machine does not let the planner read the game's memory, so it is read through Lua, which is slower.
- On 2.1.28 `entity.fluidbox` and `recipe.category` are gone from Lua; `Catalog.fluid_boxes` answers the first.
