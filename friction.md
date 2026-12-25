# Friction with the toolkit (run 14)

- **A `.fkp` wire end `arithmetic878.out` is silently dropped** when the entity's key has no `/` in it: `fk.layout.text.split_end` gives `('arithmetic878.out', None)`, the paste finds no such key and leaves
  the wire out with no word. The combinator stood unwired and its machine ran open-loop (139 bricks on a loop limited to 30). Keys with a slash (`w/arithmetic878.out`) work. Expected: a finding that a wire's end is no key.
- `fk sim play` on a folder whose planner already ran starts at the old clock unless the plan says `from start`; `--fresh` does not do that.
- `made X >= N` counts from the play's start, `have X >= N` is the store: with a chain of plans from saves only `have` says what is meant.
- Drills carry `circuit_read_resources` on by default: the ore under the drill joins the wire and a gate `iron-ore < 150` reads 29,488.
- **Growing a pipe layout beside standing pipes mixes fluids.** The grown layout (`oil2`) is right when it stands, but robots build it a piece at a time: for a moment an underground end pairs with the
  wrong partner, water runs into the light oil's line and both stay locked. `compare` finds nothing wrong (every entity is as drawn). Cured by `lua/flush.lua`, which asks each pipe what it holds and flushes what is not its net's.
  Expected: a check of what the pipes hold against the nets they were routed for, or a paste that builds a net's pipes before its machines are joined.
- `carry` refuses the spidertron's trunk ("has no inventory for ..."); its own robots do build ghosts out of it, so walking it to the site served.
- `research A B` adds behind what is queued; a technology of a pack nobody makes at the head of the queue (`physical-projectile-damage-3` wants the military one) stops all labs with no alert: `no-research` counts only an empty queue.
- **A platform's last floor cells never laid (31 h to 35 h).** 17 of the Kite's floor ghosts stood unbuilt with 33 foundations in its hub; `revive` on a bench copy refused them too, with every other thing on the hull taken away; `set_tiles` took them. Cause not found. Done in the real run by `lua/lay17.lua`: 17 foundations out of the hub's stock, 17 cells laid; nothing made.
- **`fk sim play` of a plan that ends stops the planner**, and whatever was done live since the last save lives only in the play's end checkpoint (`play-HASH.zip`): found by date and copied.
- **`fk game` refuses Lua that registers a handler**, rightly; a hand-worked switch had to wait for a real one.
- **`paste ... ghosts` of an older stage marks newer belts for a change down** (353 fast belts, `far_belt` over `farfast`): a paste over what stands should say "would downgrade" or leave better pieces alone.
- `fk sim play` has no word for a slower clock; `game.speed` set through `fk game` holds, and is the only way to think without the base ageing.
- `~/bin/fk paste` with a wire line that lacks its net number says only `w <net> red|green|copper <key> <key>`: clear and quick to mend.
- `fk paste out/greentap.fkp @0,0 ghosts --sim` (62 h) said "0 ghosts built over 4 entities" on four free cells and gave no reason; `create_entity{name="entity-ghost"}` at the same cells worked at once. The same happened with a lone pole at 59 h. A paste that builds nothing could name what refused.
- `fk game --file X.lua --sim` with no words or keys after it runs the file with no `ARGS` at all, so any script that reads `ARGS.kv` fails; one dummy word (`go`) cures it. An empty `ARGS` would be kinder.
- A drill wired to a belt puts its own remaining ore on the same wire (`circuit_read_resources` is on by default): a gate "coal < 6" read 8,172 and never opened.
