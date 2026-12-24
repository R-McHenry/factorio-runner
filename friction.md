# Where the toolkit got in the way

- Rails, trains, stops and signals are outside the toolkit, so the main transport of this run needed its own link and blueprint maker (`tf/`).
- `fk terrain read` with a negative area needs the area as one quoted argument with a leading space; otherwise it is taken for an option.
- An unset `$` parameter in a top-level `.fk` gives an error that does not name the parameter.
- `place_poles` reported groups as joined that the game held as separate networks. Bridge poles were added by hand.
- A paste is refused where the ground is not charted; walking the spidertron there first solves it.
- The far side of the run (platform, rockets, silo loads, circuit conditions on the platform's hands) also went by game script, since the toolkit has no form for another surface.
