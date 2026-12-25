# Friction (one-patch)

- `start_planner(map_gen=...)` with a control at `frequency: 0` makes the game refuse the settings ("NoiseExpression cannot be NaN"); `remake` ignores that reply and builds the
  default map, seed and all, and reports ok. Expected: the error. What works: `size: 0` with `frequency: 1`, which is how the game's own menu turns a resource off. Read the settings back.
- One Lua call that generates more than about 1,000 chunks runs into the link's time-out. In batches of 32 it is fine.
- `.fkp` keys must be `owner/local` with a declared `inst`; a bare key is refused with a message that does not say so.
- `sim play` resumes from a checkpoint although the plan's `from` save was written anew under the same name; `--fresh` is needed.
- Two `carry` orders for one entity: the second silently replaces the first's request.
- `fk game --file` in `--sim` mode reads the path from the toolkit's folder, in a plan from the plan's folder.
- **A play that is killed (or stopped with `fk sim stop`) writes over the save it began from.** The planner's server is started on `blue.zip`; the game saves on exit into the file it was started with. So `blue` became a state 75 game minutes later, silently, and `from blue` would have gone on from there. Keep copies of named saves outside the folder (`chain.sh` now does).
- **`carry A in @X,Y` followed at once by `carry B in @X,Y` loses the second**: both lines report success, but only the first item ever comes (a chest takes one item-request proxy at a time). `at +2m` between the two is the way round; a line that says "the first is still on its way" would have saved an hour of game time twice.
- Every `game --file` line in a repeat makes `sim play` read the whole world twice and, once a game minute, write a checkpoint: with a base of 10,000 pieces that is most of the play's real time. A word that says "this script changes nothing that conditions read" would help.
- `sim play` over a `from` save that was copied anew (same content, new file time) starts from the beginning in place of the latest checkpoint.
- `fk sim` status and stop are one word for two things: `sim stop` ends the play, and with no play running stops the planner.
- `sim play` resumes before the first changed line's block **began waiting**: editing a `when` that has been pending since the start replays everything (three times on 24 December, about a minute of
  clock each). New blocks at the end that begin with `when time >= N` resume at once.
- The same rewind comes from a new block whose first wait is already true when the play resumes: put the time well ahead of the clock,
  and put it after every other statement (even one before the last `on` lines replays the whole plan).
- **The clock of a long play goes to reading, not to the game.** Profiled at 20h34 of the real run (25 December): of 28 s the game ran 6 s; 17 s were `glance.pieces`
  reading back every pasted piece twice a look (0.55 s each, through Lua, as this machine does not let the process memory be opened). `tools/fk5.py`, a wrapper that touches no toolkit
  file, reuses one reading for a game minute, saves every 5 game minutes, looks every 30 s: 480 to about 1,150 updates a second.
- The checkpoint key holds the **contents** of every script an acted line named: a change to `lua/beat.lua`, which a beat has called since the start, replays the whole plan. A changed
  script needs a new name and a new line.
- `carry` over a plan's stop is fine, but changing the text after a `when` that already waits goes back to where that wait began.
