# Run 25: space-only

One ship, *Quarry*, over Nauvis. Nothing ever stands on a planet, nothing comes up from one. **There is no stone in space**, so the
start holds a fixed 10,000 stone-equivalent and the run is about spending it well.

## The start (changed, and why)
`fk sim start --kickoff --kit challenge/lua/start.lua`. The standard kit cannot begin in space (no rockets, no ground), so the kit is
replaced by a hub with six cargo bays and what stands in `lua/start.lua`: floor, belts, hands, panels, 18 collectors, 7 crushers, 10 electric
furnaces, 10 assemblers, 300 red circuits and small plates.
- Known from the start: steam power and electronics (as in the standard kit), and `oil-processing`, `space-platform`, `calcite-processing`, whose
  triggers can only fire on the ground (a pumped well, a rocket, mined calcite).
- Recipes switched on without their technology: ice melting, coal synthesis, the three advanced asteroid crushings. Their technologies cost
  Gleba's packs, and without them there is no copper, sulfur, calcite, water or coal in space at all.
- Everything else is studied with packs made aboard.

## The stone budget (stone-equivalent: brick 2, electric furnace 20, refinery 20, wall 10, rail 0.5)
Start: 2,700 stone + 3,550 bricks + 10 electric furnaces = 10,000. `python challenge/stone.py main` reads what is left and what it went into.

## How the ship works
- `make_ship.py` draws it: a north spine (assembly, fluids) and a south spine (crushers, furnaces). Each is a ring belt with a return belt inside.
- What the ring carries is a bill in a constant combinator; hands at the hub lay on what is short *and* in the hold. Each machine
  works only while the hub holds fewer than its limit (green wire, over the poles).
- Two free builders (u1, u2) take their recipe from a bill (red wire).
- Chunks: collectors and their hands are told by a decider which kinds the ring is short of, so no kind clogs the others.

## Rebuild
`challenge/play1.sh FOLDER` plays the first three game hours from nothing in about five minutes; then `drive.py` with `research.txt`.
