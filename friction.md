# Friction with the toolkit
- `play` resumes from checkpoints that do not notice a changed layout file: use `--fresh`.
- The kickoff writes surface nauvis into `world.json`; `start.sh` sets it to gleba.
- Lines a `game --file` script returns show only in the record jsonl, not in `sim read`.
- A pasted pole brings only the wires in its file; `lua/wireup.lua` connects the rest.
- `game --file X.lua` with no words has no `ARGS`, and the script fails quietly.
- `carry` puts a fuel item in the fuel slot and never in an ingredient slot of a machine that takes both; `lua/putin.lua` does the latter.
- `recipe @x,y` on a working machine destroys its contents (the game does that to scripts; a player gets them back).
- `research` only appends to the queue, there is no way to put one first.
- Pasting a layout again over standing poles leaves poles unwired; `lua/wireup.lua` after every paste.
- The spider's trunk sorts itself, so an order for many kinds arrives in part; two kinds at a time, twice, works.
- A layout with an asteroid collector that carries `chunk-filter` does not import (`import failed -1`, nothing placed, no stop); without the field it pastes. `lua/collect.lua` sets the filters on the built collector.

## Added at stages 9 and 10
- `paste ... on platform-1` with floor under the drawing also orders floor in cells left out on purpose (a collector's
  open row), so a layout cannot be re-pasted over a standing platform to replace what was shot away.
- Factorio 2.1.28 itself: some platform cells whose floor was shot away are never rebuilt by the hub, though the tile ghost
  is registered and foundations are in the hub (seen in the real game and on the bench; new ghosts on the same cell jam too,
  other cells build at once). `supply.lua` takes one foundation out of the hub and lays it after two minutes. This is the one
  place in the real run where a script builds; the material is paid from the hub.
- `carry` tops a furnace up to a full stack of fuel each time it is called with a small number: seven furnaces took 140 rocket fuel.
- A script that fails (`ARGS` nil when no words follow the file name) is recorded as a normal line and does not stop the play.
- `when have A >= n` counts only what lies in stores: circuits that requesters take the moment they are made never add up.

- `carry depleted-uranium-fuel-cell 40 out @80,77` looks only into the reactor's fuel slots ("0 out of nuclear-reactor, inventory 1") and says it was done. The spent slots need a removal order of their own (`lua/spent.lua`).
