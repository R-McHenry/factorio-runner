# Friction (one-patch)

- `start_planner(map_gen=...)` with a control at `frequency: 0` makes the game refuse the settings ("NoiseExpression cannot be NaN"); `remake` ignores that reply and builds the
  default map, seed and all, and reports ok. Expected: the error. What works: `size: 0` with `frequency: 1`, which is how the game's own menu turns a resource off. Read the settings back.
- One Lua call that generates more than about 1,000 chunks runs into the link's time-out. In batches of 32 it is fine.
- `.fkp` keys must be `owner/local` with a declared `inst`; a bare key is refused with a message that does not say so.
- `sim play` resumes from a checkpoint although the plan's `from` save was written anew under the same name; `--fresh` is needed.
- Two `carry` orders for one entity: the second silently replaces the first's request.
- `fk game --file` in `--sim` mode reads the path from the toolkit's folder, in a plan from the plan's folder.
