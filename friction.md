# Friction with the toolkit
- `fk terrain read` on Vulcanus leaves out `crater-cliff` (Terrain.cliffs holds only the entities named `cliff`-like it knows): a belt road ran through 12 cells the game refuses. I ask the game per cell instead (`blocked.txt`).
- `fk sim start --kickoff` can only make nauvis: for a planet the kit must create the surface itself and `planner/world.json` must be edited by hand to `vulcanus`.
- `recipe` on a machine that is still a ghost is reported as done and changes nothing.
- The library `Refinery` has no port for solids (coal liquefaction needs one); a net to `r1.feed` was only a count (`unresolved=2`) in the verdict, no finding named it.
- `paste ... on platform-N` lays foundation under the layout's own cells only. Where those cells ring an empty hole, the hub refuses the tile that would close the ring and it stays a ghost for ever, with no finding: 7 to 13 cells of my station, the same ones on every bench. A solid floor laid first (`out/station_floor.lua`) builds whole.
- A paste over floor torn by asteroids lays a second tile ghost beside the one the game left there; of two alike the hub builds neither.
- In a plan, whatever follows a `( )` that holds a track of only `on ... repeat` rules never runs, and `--check` says nothing.
- `when built m` never comes true when `m` lays the same belt again on cells an earlier `decon` of the plan cleared: they count as "ordered out still standing". Wait by time there.
- My own board, not the toolkit: a splitter facing W at X,Y stands on Y and Y+1.
