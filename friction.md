# What got in the way in the toolkit (nothing in it was changed)
- `tools/read_blueprint_fields.py` needs `doc-html/runtime-api.json`, which the headless game has not got; the pack falls back to the toolkit's own data.
- `tools/read_module_inventories.py` takes no `--mods-dir`, so a pack without Space Age cannot get its own.
- A pack is looked for only under `fk/facts/data/packs/`; a run that keeps its pack in its own folder needs a link there.
- A layout that lists standing poles, pasted, strips those poles of wires not in the file. `lua/hook.lua` strings the wires between new and standing poles instead.
- `spider.lua go` at tick 25 is ignored; at 5 s it works.
- Pasting over something just ordered out leaves "ordered out still standing"; 30 s between the two helps.
- `built LABEL` waits without end when one ghost's item is in no network. `fk alerts` says so, the play does not stop on it.
- `fk sim start --kickoff` on a folder that had another start refuses; a new folder is quicker than working out why.
