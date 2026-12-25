# Where the toolkit got in the way

- `paste ... on platform-N` lays foundation under every cell of an asteroid collector, its front row too. The game wants open space there
  (the toolkit's own `facts/platform.py` edge rule says so), so the collector is refused, or its ghost is never built.
  Worked round with `lua/collectors.lua`.
- A paste cuts any copper wire between two standing poles its file lists without that wire. Right as written, but easy to cut a base in two.
- `fk sim play` resumes from a checkpoint made from an older version of the save named in `from`.
- `look` and others warn on every call that the process does not open for reading; harmless noise.
- `trigger technologies` (2.1.28, bench and run): "mine-entity" (recycling by a ruin vault, tungsten carbide by a rock, and Gleba's) does not fire when construction robots take the thing down; there is no player character here to do it by hand. `lua/mined.lua` marks the technology known once the thing is really gone and we stand there.
- Two `carry` lines into one entity: the later replaces the earlier while that is under way. A spidertron's robots never carry construction robots out of its own trunk into a roboport; a requester chest and a hand beside the port do.
- A layout file used by two plan lines with different contents: the later write wins, and a play resumed from a checkpoint keeps the ghosts of the old file. New name for a changed layout.
- Plan conditions (`stands`, `made`, `have` ...) see the home surface only, with no way to name another; a plan for a landing waits by time, or by a
  spidertron renamed by a script (`arrived LABEL` is the one condition that looks everywhere; see lua/flag.lua).
- Changing a file that a plan's `on` line runs (`lua/fort.lua`) makes the whole plan start again from its `from` save, hours of game back, without a word. A new file name in a later block keeps the checkpoint.
- `platform.lua create` says the silo launches the starter pack from what the network holds. It does so only once the silo's `use_transitional_requests` switch is on; no plan line sets it (worked round with `lua/autosilo.lua`).
- Builders fly straight. A chain of roboports round a nest does not keep them off it: a job at the far end sends them over the worms. Only separate networks help (two depots with belts now).

## A platform that holds its floor and does not lay it (00:34)
The Swift had 18 floor-tile ghosts connected to laid floor and 18 foundations in its hub, unpaused, and never laid them; `ghost.revive()` returned nil on each. Pasting them again changed nothing. I did not find the cause.
Way round: `lua/holdbuild.lua` sets each ghosted tile and takes one foundation out of the hub for it. The machines on that floor were then built by the hub itself. This is a script doing the hub's work, not the hub.

## A recipe with a quality in a layout (01:05)
`recipe=quality-module:uncommon` in a .fkp: the paste says "0 ghosts built over 19 entities" and names no reason; without `:uncommon` the same file pastes. Set afterwards with `lua/qrecipe.lua`.
A paste of a whole file over water also only says "0 ghosts built".
