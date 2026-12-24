# Friction with the toolkit
- `play` resumes from checkpoints that do not notice a changed layout file: use `--fresh`.
- The kickoff writes surface nauvis into `world.json`; `start.sh` sets it to gleba.
- Lines a `game --file` script returns show only in the record jsonl, not in `sim read`.
- A pasted pole brings only the wires in its file; `lua/wireup.lua` connects the rest.
- `game --file X.lua` with no words has no `ARGS`, and the script fails quietly.
