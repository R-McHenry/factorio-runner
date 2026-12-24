# Friction with the toolkit

- **No rails in the language.** Rails, signals, stops, wagons and combinators had to be drawn by a kit of my own (`railkit.py`, geometry
  measured in the game: `lab/railtable.json`). `fk look` does not draw rails either.
- **A splitter ghost over a running belt is refused in silence** by the game, and `paste` does not say it. I lift the belt first.
- **`Requester` asks for one item only.** With ten requester chests in the kit, one chest has to serve several machines. A chest module of my
  own with several `out` ports works, but one net per item then wants one hand per item, though one hand carries all; the second net
  is reported `unrouted` when only one cell is free between chest and machine.
- **`port pc: out $c` with `c = []`** fails with a Python traceback (`'list' object has no attribute 'split'`), not a message on the line.
- A module that uses the same word as the language for a net (`net wire: ...`) gets a clear message. Good.
- `make` scripts say nothing about the logistic area: a Requester outside every roboport's reach routes as complete.
- `fk sim run ... | head` ends in a broken pipe traceback.
- What works very well: the routing of a whole works (21 machines, 600 pieces) in six seconds from thirty lines, right the first time.
- **`write.carry` to a silo**: by its tile it finds the rocket (`rocket-silo-rocket`) first and says "no inventory"; `name="rocket-silo"` is needed.
- `library/platform.lua` did its job at once (create, launch with the starter pack from the cargo). I launch mixed loads with the game's own `launch_rocket`.
- Nothing in the toolkit tells what a guard would ask every few minutes: which turrets are dry, which logistic robots are busy with what, where units
  gather, what was lost since the last look. I wrote `lab/*.lua` for these; they saved the run several times and would fit a `fk look --raid`.
- `have()`-like counts include what robots are already carrying to somewhere else; a wait on "stock >= n" can pass while nothing can be delivered.


- `W.carry(..., "in")` returns no finding when the item reaches the entity and is then taken out again by an inserter; that is right, but a line saying "delivered" on the next `see` would have saved half an hour.
- `lay` refuses `inserter` where a `fast-inserter` stands (4 of a quad's hands) though the drawing would be met by either; an option "or better" would help when a workshop is laid over its remains.
