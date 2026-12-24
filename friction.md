# Friction with the toolkit
- `fk game --file` refuses Lua that calls `script.on_event`. Sensible as a guard, but on a bench there is then no way to ask "what hit this entity"; sampling between short `fk sim run` steps stands in for it.
- `fk game --file F` gives `ARGS` only when at least one word follows the file; without a word the global is simply missing.
- `fk sim run` prints that it cannot read the game's memory on this machine (`process_vm_readv` not permitted) and falls back to Lua: it works, the message reads like a failure.
- A blueprint piece the game shifts to its own grid (a cargo bay at an odd row moves one row) comes down on its neighbours without a word; my own drawing board could not know the 2x2 grid of cargo bays.
- `fk sim start --kit FILE` on a folder that already holds a game says nothing about the kit being ignored. Only a new folder reads it.
- `build_blueprint` refuses a whole blueprint when one piece may not stand (a hand before a collector's mouth), and only says "0 ghosts". A drawing check for the ground in front of collectors would have saved half an hour.
