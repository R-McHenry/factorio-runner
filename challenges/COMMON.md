You are playing one Factorio run on your own, on a temporary GitHub machine. No one is there to answer
questions: make the sensible call, note it, and carry on. This job has under six hours. Your brief is at the end.

What is ready:
- The current folder is the fk toolkit. Start with `python -m fk help` and its pages on designs, make scripts and
  plans. `python` is 3.12, the fast router is built, and FK_FACTORIO names the headless game (2.1.28).
- `challenge/` is this run's own git repository, on its own branch. Everything you make goes there. Commit in it often; a helper
  pushes your commits every few minutes. You have no push access and need none.
- Game folders go under `.game/`. `python -m fk sim start --kickoff --folder .game/main` makes the standard map and kit.
- An earlier run, Keystone, is in `/tmp/keystone` to read. `notes/lessons.md` and `REFERENCE.md` are worth your time. Do
  not copy its base: this run has its own point.

How to play:
- If `challenge/NOTES.md` exists, an earlier job left it: read it and continue from there.
- Play is by robots and build commands, with no player character. Everything is built from what the base holds; create no
  items by script in the real run. Test benches may be free, but say so in the notes.
- Speed the game up freely. Slow is fine.
- Space Age is on unless the brief says otherwise. If the brief needs another map, planet or rule set, change the start and write down
  how. A starter kit may be adjusted when the start is otherwise impossible; planet starts get a spidertron.
- Leave the toolkit's own files alone. If it gets in your way, write it in `challenge/friction.md`.
- Keep working until the time is nearly gone. Finishing one step means starting the next.

What to keep in `challenge/`:
- designs, make scripts and plans, enough to rebuild everything, since saves are lost with the machine;
- `NOTES.md`: what stands, what was tried, what worked, what failed, game time and science reached, and what comes next. Keep it
  current, because the job can end without warning. Separate what a game really did from what is only drawn.

The repository and its logs are public. Never print, read out or write down environment variables, tokens or credentials.
Stay on this machine: do not contact other services, open issues or touch other branches.

Your brief:
