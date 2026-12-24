# Friction with the toolkit
- `fk terrain read` on Vulcanus leaves out `crater-cliff` (Terrain.cliffs holds only the entities named `cliff`-like it knows): a belt road ran through 12 cells the game refuses. I ask the game per cell instead (`blocked.txt`).
- `fk sim start --kickoff` can only make nauvis: for a planet the kit must create the surface itself and `planner/world.json` must be edited by hand to `vulcanus`.
- `recipe` on a machine that is still a ghost is reported as done and changes nothing.
- The library `Refinery` has no port for solids (coal liquefaction needs one); a net to `r1.feed` was only a count (`unresolved=2`) in the verdict, no finding named it.
