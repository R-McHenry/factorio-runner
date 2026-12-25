# Friction (run 02, sushi)

- `fk sim play` resumes from a checkpoint after a layout file a plan pastes has changed; the old layout is in the game and nothing says so beyond the line `resumed from checkpoint`. It cost an hour of wrong conclusions. What works: `--fresh` always.
- A drill's circuit connector gives out the ore under it unless `circuit_read_resources=false` is written; the count wire then reads tens of thousands and shuts every drill.
- Re-pasting a pole gives it the wires of the file; a belt or a hand keeps its old wires. A `cut` line is needed.
- `paste` of a layout over ghosts beside a missing roboport: nothing says a chunk of it lies outside every port.
- A paste leaves what an older paste put down and the new file no longer has: two pipes of an old route stayed and joined light oil to gas an hour of game time later. Nothing says what stands that no current layout wants. What works: route once, keep the route in a file, and take old pipes up before pasting a new one.
- On a platform the hub never lays a floor cell that would close off a hole, and says nothing: the ghosts just stay. The floor has to be solid; `sushi.floor_lua` fills the holes. SPEC K26 says a paste puts foundation under what it occupies; it does not mention holes.
- `fk game --file` with a first word that is a negative number (`-40,60`) loses it; a dummy word first helps.
- A new planner folder plays for the force `lab`: a platform of the player's force never builds what is pasted. Copying `planner/world.json` from the run's folder puts it right.

- **`when alert ...` in a repeat costs real time.** `repeat 1m when alert no-research` reads the whole base through Lua every game minute (the
  play says "read through Lua, not from its memory"). With 9,000 entities that took about eight seconds each, and the game ran at 6x instead of
  19x. A plan cannot see this; `game.tick` measured over ten seconds showed it, exactly one game minute each time. I use `when time > 1m` and longer repeats.
- A platform's or planet's ghost over a cliff stays "none stand" in `fk alerts`: five pieces on Fulgora never got built and no alert said why.
- `cargo-landing-pad` snaps to an even grid. A layout with an odd centre is accepted by the paste and lands one cell off, on top of its neighbour.
- Pasting a ship's design again over the standing ship orders foundation under the asteroid collectors' own front cells (`foundation under 9 cells`).
  The ghosts can never be laid, and as long as they lie there the collectors say `no_path` and catch nothing: the ship flew with empty tanks and fell
  back to Nauvis (test bench f2). `lua/nofloor.lua` takes them back. The paste should leave cells free that a placed collector needs as open space.

- `paste` over standing pieces adds circuit wires but leaves old ones: a hand moved from one decider to another went on obeying both, and nothing said so
  (it does cut copper wires the layout lacks, and says it). `lua/unred.lua` cut them.
- "N pieces the game refuses a player, not pasted" names neither the piece nor the place. One of them was the offshore pump, blocked by a cliff: five game
  hours without oil. One line per refused piece would have shown it at once.
- `paste` of a ship lays foundation under every cell of a collector's footprint, its mouth too, and then the collector cannot stand; the report counts it as
  "0 ghosts built over 164 entities", as if it stood.
- `sim` has no word that lists the wishes, cargo and loading of a silo or a platform; `lua/silof.lua`, `askmin.lua`, `orbit.lua` do it here.
