# Friction with the toolkit
- `fk game --file` refuses Lua that calls `script.on_event`. Sensible as a guard, but on a bench there is then no way to ask "what hit this entity"; sampling between short `fk sim run` steps stands in for it.
- `fk game --file F` gives `ARGS` only when at least one word follows the file; without a word the global is simply missing.
- `fk sim run` prints that it cannot read the game's memory on this machine (`process_vm_readv` not permitted) and falls back to Lua: it works, the message reads like a failure.
- A blueprint piece the game shifts to its own grid (a cargo bay at an odd row moves one row) comes down on its neighbours without a word; my own drawing board could not know the 2x2 grid of cargo bays.
