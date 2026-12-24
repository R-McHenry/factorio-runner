# Friction with the toolkit (run 14)

- **A `.fkp` wire end `arithmetic878.out` is silently dropped** when the entity's key has no `/` in it: `fk.layout.text.split_end` gives `('arithmetic878.out', None)`, the paste finds no such key and leaves
  the wire out with no word. The combinator stood unwired and its machine ran open-loop (139 bricks on a loop limited to 30). Keys with a slash (`w/arithmetic878.out`) work. Expected: a finding that a wire's end is no key.
- `fk sim play` on a folder whose planner already ran starts at the old clock unless the plan says `from start`; `--fresh` does not do that.
- `made X >= N` counts from the play's start, `have X >= N` is the store: with a chain of plans from saves only `have` says what is meant.
- Drills carry `circuit_read_resources` on by default: the ore under the drill joins the wire and a gate `iron-ore < 150` reads 29,488.
