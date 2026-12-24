# Friction (one-patch)

- `start_planner(map_gen=...)` with a control at `frequency: 0` makes the game refuse the settings ("NoiseExpression cannot be NaN"); `remake` ignores that reply and builds the
  default map, seed and all, and reports ok. Expected: the error. What works: `size: 0` with `frequency: 1`, which is how the game's own menu turns a resource off. Read the settings back.
- One Lua call that generates more than about 1,000 chunks runs into the link's time-out. In batches of 32 it is fine.
