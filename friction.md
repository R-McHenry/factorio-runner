# Toolkit friction
- `fk sim` 2.1.27 blueprint paste: a blueprint that holds tiles together with entities is refused on a platform; a blueprint entity with an unknown signal name is dropped without a word (the paste only returns a smaller count).
- `fk/library/spider.lua carry` is refused for inserters loading a spidertron; `requests` works.
- No toolkit command reports a wire that is longer than its reach; the game drops it in silence. `lib/fac.py BP.check` does it here.
- `play --folder F PLAN` needed the fix in commit a5f0ae6 on Python 3.12.3.
- No built-in view of "which recipe did this machine run, second by second"; a recorder on `script.on_nth_tick` over rcon filled the gap and found most faults.
- `spider.lua deploy` puts the spidertron down with `trash_unrequested` on; within a second its ten robots are in the trash slots and nothing it is told to do happens. It should come down with it off, or ask for its robots itself.
- `spider.lua drop` says nothing of what a rocket or a hub refuses; a request with a minimum delivery above one rocket's load (rounds: 50) waits for ever without a word.
- A blueprint pasted over a standing combinator adds its wires and keeps the old ones too; nothing says so. Moved combinators have to be taken up first. A paste mode that replaces the wires would have saved five game hours.
- A ghost pasted on ground that is still under a deconstruction order is refused in silence.
