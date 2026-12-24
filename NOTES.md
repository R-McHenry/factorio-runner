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
| 12:48 | save p3; coal station (`coalpower.py`: 16 boilers, 32 engines), western guard, far iron field (290,-54), far oil field (170,240) follow |
| 24:08 | **total blackout** (see below), relit by the spidertron |
| 30:21 | station and its coal drills on a grid of their own, tied by a power switch with a latch |
| 31-43 | second platform, the **Kite** (four thrusters); eastern guard; solid fuel for the boilers |
| ~43 | **the Kite flies to Fulgora and lands a pad, a port, rods, accumulators and a scrap yard**; back unharmed, twice |
| ~47 | recycling researched; the sorter on Fulgora runs for real; first holmium ore on its ring |
| 48:40 | **coal out, all 40 generators cold.** New: solar field, coal under the labs, latch retuned |
| 50:30 | 102 solar panels, 52 accumulators; iron, copper and oil roads mended |

47 rockets launched by 50 h. Science made: red 22.9k, green 22.4k, blue 14.9k, plus black, white, purple, yellow in smaller lots.

## Order of what was pasted live since 12:48
Everything is in `out/NAME.fkp`; `python -m fk paste out/NAME.fkp @0,0 ghosts --sim`:
coal60, limits3, guards, of_1..of_5, oil3, of_pipe, of_jacks, of_guard, of_6, platform Kite + ship_floor, requesters, copper120, relief2, iron_in, plastic4, taps, shops, accus | (24 h, blackout) | cut of the coal grid,
grid1, grid2, grid4, grid3 | (30:21) | east_guard, coal3, solid, sulfur2, sulfur2b, chests, ship.fkp on platform-2 + the hub's wire, sulfur3, speed modules in 11 northern copper drills, lay17, feed, radars, fuel2, fuel3, floor fix |
Fulgora: yard_f, ring_f, scrap, keep_f, (second flight) keep2, holm | (48:40) solar_0..2, coal5, repairs by re-pasting ncu_belt, ncu_guard, farfast, far_mine, far_guard, far_4, raid1, of_guard, of_pipe, of_jacks.
Do not paste `far_belt` again: it is the old, slower belt, and marks the standing one for a change down.

## Scripts and plans since then
`coalpower east_guard solid sulfur2 sulfur3 feed fuel2 fuel3 raid1 radars grid solar coal5` (home), `ship` (the Kite), `sieve holm make_holm holm_hands` (Fulgora). `standing.py` caches the world up to plastic4.
`ship.plan` is the play that runs now (from a named save, rounds and research kept). `fbench.plan`, `tb.plan` are **benches** in another folder (`.game/t`), with free items: only there was anything given.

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
- **24:08, blackout.** The station's coal drills hung on the grid they feed: less power, less coal, less power. Now a latch on four accumulators drops the base before the drills slow.
- **48:40, blackout again, for want of coal itself**: the drills had dug out what was under them; 110k lay beside them under the labs. Nothing measured *ore left under the drills*, the one thing not on a wire. The latch was too lax as well
  (it let go at 80 of 400, long after the accumulators' small output had been passed); at 385/260 it worked at once.
- **Builders (construction robots) died by about 1,200, and it was the rounds that killed them**: `ammo.lua` leaves item requests on turrets, builders carry them, also to outposts under siege. Rounds are now asked only inside the core and along the copper road;
  ghosts of what dies are switched off (`force.create_ghost_on_entity_death=false`), so nobody flies out unasked. With that, 8 builders lived where 10 had died in two minutes.
- The game runs 30 to 60 minutes a minute, also while one thinks. `game.speed` holds: 3 to think, 10 to build. Found late; much ore and many turrets went for nothing.
- Outposts of four turrets do not last at evolution 0.6; 28 at once, with the rounds ordered every few seconds, took the oil field back.
