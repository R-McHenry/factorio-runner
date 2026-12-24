# Friction
- `fk paste`/`paste` of a layout over a standing requester chest puts the design's request back over one set by `request` (paste only what is new).
- A requester at exactly 25 cells east of a port's centre is outside its area (x0-25 <= x < x0+25): no word from compile or alerts.
- `fk sim play` reads the game through Lua here (no permission on the process), slower.
- `route()` on a layout where every net is `keep` (plan_routes says so) drops nets that share a belt one a lane (`cuore|cucoal`) and reports them unrouted. Way round: `skip=` every net plan_routes keeps.
- `paste X ghosts` + `when built` right after a `decon` of the same cell counts the old, marked entity as built; then the robot takes it. Wait 30 s between.
- A paste over a belt that is ordered out and not yet fetched cancels the order (the belt stays, with what is on it), and `built` then never comes true: "10 ordered out still standing". Wait until they are gone.
- A paste into ground the game has not generated yet is refused whole, and in a play nothing says so: the line reads "paste" as if done. `force` generates it. The `ghosts` line in the record should say `refused` in the table.
- `alert ...` in a condition (`on study when alert no-research`) makes every look read the whole base: with ghosts standing a play ran at a fifth of its speed. A timed rule does the same work.
- An underlying net grown from one end drops its paired net on the same belt without a finding until the whole is judged (coal beside plates in a furnace row).
- The router took over five minutes for one ore strand of 230 cells and none at all for the same strand from sixteen drills; hand-drawn trunks (a module with straight belts) cut it to seconds.
- `hop` race: an entity ordered out and pasted again before a robot has come is "built" at once, and then the robot takes it away.
- A strand with `no route` says neither which cells shut it in nor that a pole does: coal for three rows failed for twenty minutes until its poles were left out of `keep_off`. A finding that names the wall ("closed by small-electric-pole at 58,51") would have ended it at once.
- A net whose sources drop on both lanes of a drawn belt cannot enter a furnace row (coal on one lane), and the router says only "no carrier joins them".
- `carry depleted-uranium-fuel-cell 40 out @reactor` looks in the fuel slot, finds 0 and says so only as a warning in a play's log: for ten hours of plans the spent cells
  were "carried out" and stayed. At fifty the reactor stopped and the base with it. It wants `--inventory burnt_result`. A default that picks the spent slot when the item is a
  burnt result, or a louder line for a carry of nothing, would have saved a blackout.
- A play looks at its conditions every 10 game seconds; on ten thousand pieces the look takes 0.3 s, as long as the ten seconds themselves. `play(look=)` exists, the command line has
  no word for it (`fast/sitecustomize.py` sets it from outside): 60 s looks made plays three to five times faster.
