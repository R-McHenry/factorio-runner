# Friction (run 02, sushi)

- `fk sim play` resumes from a checkpoint after a layout file a plan pastes has changed; the old layout is in the game and nothing says so beyond the line `resumed from checkpoint`. It cost an hour of wrong conclusions. What works: `--fresh` always.
- A drill's circuit connector gives out the ore under it unless `circuit_read_resources=false` is written; the count wire then reads tens of thousands and shuts every drill.
- Re-pasting a pole gives it the wires of the file; a belt or a hand keeps its old wires. A `cut` line is needed.
- `paste` of a layout over ghosts beside a missing roboport: nothing says a chunk of it lies outside every port.
- A paste leaves what an older paste put down and the new file no longer has: two pipes of an old route stayed and joined light oil to gas an hour of game time later. Nothing says what stands that no current layout wants. What works: route once, keep the route in a file, and take old pipes up before pasting a new one.
- On a platform the hub never lays a floor cell that would close off a hole, and says nothing: the ghosts just stay. The floor has to be solid; `sushi.floor_lua` fills the holes. SPEC K26 says a paste puts foundation under what it occupies; it does not mention holes.
- `fk game --file` with a first word that is a negative number (`-40,60`) loses it; a dummy word first helps.
- A new planner folder plays for the force `lab`: a platform of the player's force never builds what is pasted. Copying `planner/world.json` from the run's folder puts it right.
