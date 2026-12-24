# Friction (run 02, sushi)

- `fk sim play` resumes from a checkpoint after a layout file a plan pastes has changed; the old layout is in the game and nothing says so beyond the line `resumed from checkpoint`. It cost an hour of wrong conclusions. What works: `--fresh` always.
- A drill's circuit connector gives out the ore under it unless `circuit_read_resources=false` is written; the count wire then reads tens of thousands and shuts every drill.
- Re-pasting a pole gives it the wires of the file; a belt or a hand keeps its old wires. A `cut` line is needed.
- `paste` of a layout over ghosts beside a missing roboport: nothing says a chunk of it lies outside every port.
