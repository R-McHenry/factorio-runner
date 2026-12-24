# Where the toolkit got in the way (none of its files were changed)
- **Floor ghosts on a platform are not all built.** After a paste the hub leaves about one floor ghost in ten standing for good (the floor is in the hold, nothing is said). `revive` on them fails too; cause not found. Way round: `lua/floorfix.lua` lays those cells and takes one floor from the hold for each.
- **Pasting twice makes floor ghosts twice**, and floor is pasted under a collector's mouth, where it blocks the collector. Way round: lay the floor from the drawing's own list first, paste, then `*_floor.lua tidy=1` takes back what is outside the list.
- **No floor is laid under an underground pipe**, and on a platform a pipe does not run under empty space, so a routed fluid net comes out cut in two while its verdict says complete. `make_ship.py` lays that floor itself.
- **`fk compare` takes no surface**, so it cannot check a ship against its drawing. `sync.py` does that here.
- **`fk game` without extra words leaves `ARGS` nil** in the Lua file; a script that reads `ARGS.kv` needs one dummy word.
- **A paste sets every setting back to the drawing**, also on pieces already there. Right, but easy to forget: numbers changed by hand in the running game are gone after the next paste.
- (Mine, not the toolkit's.) **A ring belt whose bill adds up to more than it holds stops dead**, and nothing on it can ever move again: about 860 things on 130 belts. Taking up 36 belts by the hub and laying them again freed it.
- **`fk sim stop` ends a game without saving it, and says nothing**; `fk sim start` on the same folder then begins a new one at tick 0. It cost this run its first replay (75 game hours). `fk sim save NAME` first.
