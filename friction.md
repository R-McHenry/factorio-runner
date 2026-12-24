# Where the toolkit got in the way
- A second `carry` of another item into the same chest or port replaces the first or asks for the same slot (two proxies both on stack 1): only one arrives.
- `fk sim play` resumes from a checkpoint when the plan's text is the same, even though the pasted files or lua it names have changed: an hour was
  spent reading an old game. `--fresh` is the way; the resume line is easy to miss.
- A `paste` over ground not generated pastes nothing and the plan goes on; only the record's `lines` say so. The play's own output does not.
- `when made`, `when have` and `when ghosts` look at Nauvis only; on another planet the technology a craft opens (`when research X`) can stand in.
- `on` has no `not`. The research queue takes seven.
- fk's paste lays floor under an asteroid collector's mouth and the game then refuses the collector.
- `spider.lua drop` answers with what went into the pod but not with what did not fit (a pod holds ten stacks).
- `fk terrain read` has no surface option (`challenge/ground.py` calls the library instead).
- `sim load` and `sim save` need a running planner; a `play` that starts its own stops it at the end, so the end state is lost unless a planner was up before.
- An offshore pump the game refuses is only named as "1 pieces the game refuses", without the cell.
