# Run 14, all-circuits: "The Ledger"

**The point of the run: every process is measured and every process is gated.** No machine that makes, digs, melts or pumps runs without a condition
read from a wire or from the robots' network. Every builder script ends with an audit line (`audit: N of N machines gated`).

## How it works
- **The ring** (`ring.py`): one belt loop, read whole by one belt piece (`circuit_contents_read_mode=2`). Every item on it has a setpoint. Whoever puts an item on
  stops at that number: makers' machines and hands, and the last tile of each trunk (a belt piece that is switched off). Anybody may stand anywhere on the loop.
- **Red wire = the loop's ledger, green wire = the store's ledger** (the kit's roboport reads the robots' network). Both ride on the power poles. Makers for the loop hang on red, makers for the store on green.
- **The feeder**: one hand, one requester chest, a board (constant combinator) and one arithmetic combinator. Board minus loop = the hand's filter, the board = the chest's request. Brings whatever comes by robot.
- **The purge**: a hand whose filter is loop minus ceiling board: takes off what is too much and whatever is on no list.
- **Smelters and mines** (`growth.py`, `steel.py`, `east.py`): each works has its own wire; its belts are read whole; drills stop on ore, coal hands on coal, furnaces on plates.
- **Oil** (`oilworks.py`): tanks on a wire; wells and refineries stop on gas, crackers run on heavy and light, plastic and sulfur on gas and store both.

- **Bridges** (`labs.py: bridge`): a hand between two loops; its filter is the far loop's board minus what the far loop and the bridge's own belt hold. Ring 1 gives ring 2 steel, bricks and packs, ring 2 gives ring 3 packs and ring 4 steel, red circuits and engines.
- **Rings**: 1 = the mall, red, green, black and the first labs; 2 = red circuits, engines, blue, purple; 3 = nothing but packs, with labs inside and out; 4 (north) = blue circuits, electric engines, batteries, robot frames, low density structures, the silo, everything a platform is made of.
- **The station** (`station.py`): the hub is the ledger, one red wire from it gates every crusher, collector, furnace, bench and hand. Its places are those of the toolkit's own Lantern (`spine/lantern.fk`).

## To build it again
`python -m fk sim start --kickoff --folder .game/main`, then in `challenge/`: `python make_plant.py; python make_oil.py; python base.py; python labs.py` (the last writes every stage up to the third loop), then `python make_oil2.py; PYTHONPATH=.. python mkflush.py; python north.py; python metal.py; python defence.py; python arms.py; python packs.py; python station.py`
(each of these writes only its own stages; what is in `out/` in git is what was pasted). Then the plans, each from the save the one before leaves:
`open grow ring grow2 steel east oil blue labs north north1(silo.plan) north2 north3 space`. A few minutes of real time each at most.
What was changed from the standard start: nothing. No item was made by script in the real run. Lua the plans call: `go` (walks the spidertron), `flush` (a pipe's flush button), `ammo` (item requests on turrets, as a player leaves by hand), `study` (fills the research queue), floor ghosts for the platform.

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
| 2:51 | ring 2: red circuits, engines, blue packs |
| 3:01 to 3:10 | rings 1 and 2 on fast belts; 38 labs on ring 3 |
| 3:16 | circuits join ring 2 from inside, on the free lane: red circuits 12 -> 45 a minute, blue packs 10 -> 30 |
| 4:58 | chest makers; oil works grown (advanced, crackers, lubricant, acid, rocket fuel), ring 4, 40 MW from the kit's reactor |
| 5:03 | second guard: 44 turrets on the north side, rounds ordered by `ammo.lua` |
| 5:30 | western iron (616k): iron plates 750 -> 1,050 a minute |
| 6:22 | **rocket silo** |
| 6:54 | **first rocket, the platform "ledger" over Nauvis** |

## What failed, and why
- **5:50, first try: the reactor was lost.** A pack of small biters came from the north between clumps of four turrets with six magazines each, and with no power everything stopped. That line of time was given up and played again from 4:58 with a guard line without gaps.
- The home iron field (279k) was empty at about 5:50 as well: look at what is left under the drills (`lua/ore.lua`), not only at the belts.
- A silo's hands need filters: a plain hand puts anything into the rocket's hold. And a silo sends nothing to a platform until its `use_transitional_requests` is on.
- An iron chest is on no network: a maker gated by the store alone filled it with 114 steel chests. The chest's own wire gates it now.
- Blue packs ate every red circuit before the makers behind them: a reserve (`advanced-circuit > 8` on their hands) lets the last few pass.
- A `decon` box takes poles too: one pole gone stopped ring 2.
- Recipe changed at a bench while its hand was in mid-swing: the hand holds the old item for ever. A recipe may change only after the gate has closed and some seconds have passed.
- Drills report the ore under them on their wire unless told not to.
- Hands with a circuit filter and no positive signal take *anything*: they need a condition `anything > 0` too.
- Coal gates on a feed belt must allow a whole lane, else the coal runs to the far furnaces and the near ones starve.
- Plain hands (0.83 a second) throttle cable and circuit makers on a loop: fast hands there, and bulk circuits in works of their own.
