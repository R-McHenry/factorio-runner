# Run 14, all-circuits: "The Ledger"

**The point of the run: every process is measured and every process is gated.** No machine that makes, digs, melts or pumps runs without a condition
read from a wire or from the robots' network. `python CHALLENGE/works` scripts end with an audit line (`audit: N of N machines gated`).

## How it works
- **The ring** (`ring.py`): one belt loop, read whole by one belt piece (`circuit_contents_read_mode=2`). Every item on it has a setpoint. Whoever puts an item on
  stops at that number: makers' machines and hands, and the last tile of each trunk (a belt piece that is switched off). Anybody may stand anywhere on the loop.
- **Red wire = the loop's ledger, green wire = the store's ledger** (the kit's roboport reads the robots' network). Both ride on the power poles. Makers for the loop hang on red, makers for the store on green.
- **The feeder**: one hand, one requester chest, a board (constant combinator) and one arithmetic combinator. Board minus loop = the hand's filter, the board = the chest's request. Brings whatever comes by robot.
- **The purge**: a hand whose filter is loop minus ceiling board: takes off what is too much and whatever is on no list.
- **Smelters and mines** (`growth.py`, `steel.py`, `east.py`): each works has its own wire; its belts are read whole; drills stop on ore, coal hands on coal, furnaces on plates.
- **Oil** (`oilworks.py`): tanks on a wire; wells and refineries stop on gas, crackers run on heavy and light, plastic and sulfur on gas and store both.

## To build it again
`python -m fk sim start --kickoff --folder .game/main`, then in `challenge/`: `python make_plant.py; python base.py; python growth.py; python ring.py; python steel.py; python works.py; python east.py; python oilworks.py; python guard.py`
(each later script rewrites the earlier stages' files with the same content plus its own; `growth.py` must have run before `east.py` for nothing: only `out/` of the last one is used, except `c*.fkp`, `b*.fkp` and `open.fkp` from `base.py`).
Then the plans in this order, each from the save the one before leaves: `open grow ring grow2 steel east oil blue`. About 15 minutes of real time in all.

## What a real game did (game time)
| at | |
|---|---|
| 0:14 | electric drills known (35 red packs from the kit's three assemblers) |
| 0:18 | iron, copper, coal, stone mined and smelted |
| 0:30 | ring 1 running, every item at its setpoint to the piece |
| 0:42 | green science, 8 labs |
| 1:08 | steel works |
| 1:41 | eastern coal, iron, copper trunk, circuit works |
| 2:05 | oil works: 3 wells, 3 refineries |

## What failed, and why
- Recipe changed at a bench while its hand was in mid-swing: the hand holds the old item for ever. A recipe may change only after the gate has closed and some seconds have passed.
- Drills report the ore under them on their wire unless told not to.
- Hands with a circuit filter and no positive signal take *anything*: they need a condition `anything > 0` too.
- Coal gates on a feed belt must allow a whole lane, else the coal runs to the far furnaces and the near ones starve.
- Plain hands (0.83 a second) throttle cable and circuit makers on a loop: fast hands there, and bulk circuits in works of their own.
