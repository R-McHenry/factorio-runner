# What was done by hand from o25 on

Plans o25-o28 keep home going (pastes, ammunition rounds, saves); the ships and Fulgora were driven from a shell beside them. To repeat it, in this order.
`G` = `python -m fk game --sim --folder .game/main --file challenge/lua/`, `P` = `python -m fk paste challenge/out/... --sim --folder .game/main`.

**Second freighter (hour 47-54)**
1. `python -m fk game ... --file platform.lua create name=ship2`; `G ask.lua name=ship2 space-platform-foundation:400` and the parts `P ship1.fkp @0,0 ghosts on platform-3` calls short.
2. `out/ship_floor.lua` for the floor, `P ship1.fkp`, then `G dedup.lua x platform-3 -9` (floor ordered twice, and in the collectors' mouths).
3. When it stands: `G ghc3.lua x name=ship2` (three collectors, the middle one metal only), `G nofloor.lua platform-3`. `G coll.lua x` must say `working`.
4. Rounds, 40 electric engine units, spares: `G ask.lua name=ship2 ITEM:N ...`; `G wt.lua ship2` says what is still to come.

**Fulgora (hour 47-64)**, layout `out/fulgora.fkp` at `@-204,-110 on fulgora`; stages in `o25.plan`
1. After each change of `make_fulgora.py`: run it, paste the whole file again.
2. `G spent.lua fulgora` takes dug-out drills down; the spidertron's robots may carry them off, then walk it to the new sites:
   `python -m fk game ... --file spider.lua go X,Y unit=spider-f`.
3. Makers whose work is done: `G retire.lua fulgora iron-stick lightning-rod electromagnetic-plant recycler rocket-silo` (after the silo stands).
4. `G unred.lua x cut` once, after the second decider is in: old red wires stay on the voiding hands.
5. A jammed ring: `G lift.lua fulgora -212,-22,-172,-22`, then paste again.
6. A fresh build of the file has no spent drills in it: `make_fulgora.py --far` puts back the drills of the two far fields (dug out here at hours 58 and 64).

**Trips**: NOTES.md, "The trip that works".

**Looking**: `starve.lua SURFACE` (who lacks what), `flow.lua x ITEM..` (made and used per minute, home), `ful.lua x`, `ghosts.lua fulgora`, `silof.lua x`,
`orbit.lua x`, `labs2.lua x`, `scrap.lua fulgora scrap`, `omap.lua x ORE x0,y0,x1,y1`.
