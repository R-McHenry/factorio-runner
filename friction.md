# What got in the way in the toolkit (nothing in it was changed)
- `tools/read_blueprint_fields.py` needs `doc-html/runtime-api.json`, which the headless game has not got; the pack falls back to the toolkit's own data.
- `tools/read_module_inventories.py` takes no `--mods-dir`, so a pack without Space Age cannot get its own.
- A pack is looked for only under `fk/facts/data/packs/`; a run that keeps its pack in its own folder needs a link there.
- A layout that lists standing poles, pasted, strips those poles of wires not in the file. `lua/hook.lua` strings the wires between new and standing poles instead.
- `spider.lua go` at tick 25 is ignored; at 5 s it works.
- Pasting over something just ordered out leaves "ordered out still standing"; 30 s between the two helps.
- `built LABEL` waits without end when one ghost's item is in no network. `fk alerts` says so, the play does not stop on it.
- `fk sim start --kickoff` on a folder that had another start refuses; a new folder is quicker than working out why.

- `game.tick_paused=true` does not hold under `fk sim play`: the player goes on stepping ticks, so there is no stopping the clock to think in a raid.
- `LuaEntity.fluidbox` is gone in 2.1.28 (`get_fluid_contents()` works), and `game.map_gen_settings` too.
- A paste of a requester chest over a standing one leaves its requests as they were, without a word.
- Nothing warns of a logistic condition or a requester chest outside robot cover: both sit still for ever.
