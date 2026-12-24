# Friction (one-patch)

- `start_planner(map_gen=...)` with a control at `frequency: 0` makes the game refuse the settings ("NoiseExpression cannot be NaN"); `remake` ignores that reply and builds the
  default map, seed and all, and reports ok. Expected: the error. What works: `size: 0` with `frequency: 1`, which is how the game's own menu turns a resource off. Read the settings back.
- One Lua call that generates more than about 1,000 chunks runs into the link's time-out. In batches of 32 it is fine.
- `.fkp` keys must be `owner/local` with a declared `inst`; a bare key is refused with a message that does not say so.
- `sim play` resumes from a checkpoint although the plan's `from` save was written anew under the same name; `--fresh` is needed.
- Two `carry` orders for one entity: the second silently replaces the first's request.
- `fk game --file` in `--sim` mode reads the path from the toolkit's folder, in a plan from the plan's folder.
- **A play that is killed (or stopped with `fk sim stop`) writes over the save it began from.** The planner's server is started on `blue.zip`; the game saves on exit into the file it was started with. So `blue` became a state 75 game minutes later, silently, and `from blue` would have gone on from there. Keep copies of named saves outside the folder (`chain.sh` now does).
- **`carry A in @X,Y` followed at once by `carry B in @X,Y` loses the second**: both lines report success, but only the first item ever comes (a chest takes one item-request proxy at a time). `at +2m` between the two is the way round; a line that says "the first is still on its way" would have saved an hour of game time twice.
