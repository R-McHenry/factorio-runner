# Friction
- `fk paste`/`paste` of a layout over a standing requester chest puts the design's request back over one set by `request` (paste only what is new).
- A requester at exactly 25 cells east of a port's centre is outside its area (x0-25 <= x < x0+25): no word from compile or alerts.
- `fk sim play` reads the game through Lua here (no permission on the process), slower.
- `route()` on a layout where every net is `keep` (plan_routes says so) drops nets that share a belt one a lane (`cuore|cucoal`) and reports them unrouted. Way round: `skip=` every net plan_routes keeps.
- `paste X ghosts` + `when built` right after a `decon` of the same cell counts the old, marked entity as built; then the robot takes it. Wait 30 s between.
- A paste over a belt that is ordered out and not yet fetched cancels the order (the belt stays, with what is on it), and `built` then never comes true: "10 ordered out still standing". Wait until they are gone.
