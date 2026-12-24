# Where the toolkit got in the way

- `paste ... on platform-N` lays foundation under every cell of an asteroid collector, its front row too. The game wants open space there
  (the toolkit's own `facts/platform.py` edge rule says so), so the collector is refused, or its ghost is never built.
  Worked round with `lua/collectors.lua`.
- A paste cuts any copper wire between two standing poles its file lists without that wire. Right as written, but easy to cut a base in two.
- `fk sim play` resumes from a checkpoint made from an older version of the save named in `from`.
- `look` and others warn on every call that the process does not open for reading; harmless noise.
