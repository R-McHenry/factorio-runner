# Run 14, all-circuits: "The Ledger"

**The point of the run: every process is measured and every process is gated.** No machine that makes, digs, melts or pumps runs without a condition
read from a wire or from the robots' network. Every builder script ends with an audit line (`audit: N of N machines gated`).

## Where it stands (last reading 01:20 UTC: 154 techs, 68.0 h, studying research-speed-5 at 19 percent; all of it in the real game)
- **154 technologies**, of which in the last five hours of game: lightning-collector (1,000 EM packs made on Fulgora), landing-pad-unloading-bay, quality-module-2, explosive-rocketry, stronger-explosives-2, braking-force-3, military-4, refined-flammables-2, elevated-rail, laser-weapons-damage-2, inserter-capacity-bonus-4, two levels of mining-productivity. Logistics-3 closed the first six hours; then in ten more minutes of real time: tank, distractor, follower-robot-count-2, discharge-defense-equipment, personal-laser-defense-equipment, worker-robots-storage-3, laser-shooting-speed-3, stronger-explosives-3.
- **Packs made**: red 34.4k, green 33.1k, blue 23.8k, white 9k, black 7.0k, purple 5.5k, yellow 3.3k, EM 1.8k (Fulgora). Rockets: 91.
- **Every machine is gated, 623 at the last count** (`lua/audit.lua show=9`), on Nauvis, Fulgora and both platforms. What the labs study is gated too, by the packs on their own loop (`lua/turn.lua`, called every six seconds from a shell loop: it is not in the play).
- Nauvis: four loops, 52 labs, 443 solar panels, some 700 batteries and a 16-boiler coal station as reserve; iron from the east (one fast belt; what looked like its ceiling was two yellow splitters, see below), copper from the west (1.47M under 16 drills), oil at home and in the south (7 jacks when whole). Ledger (white packs) and Kite in orbit, both hubs at 5000.
- Fulgora: scrap, EM packs, a rocket silo of its own, six lightning collectors; in store at the last look (64.5 h) 540 EM packs, 5,000 steel, 3,200 blue chips, 1,400 structures.
- **What was put in by script in the real run**: one floor cell of the Kite (paid for from its hub); machines' recipes, gates and setpoints; ghosts, orders to take up and orders for rounds, all of which robots carried out. When a bench got another recipe, what lay in it was moved to its new slots or the nearest chest by script (`lua/swap.lua`, `lua/fbx.lua`). No items were made by script. Benches with free items were in another folder.
- **Only drawn, not standing**: `fcirc` (Fulgora circuits), the first western copper try, a pad on Fulgora (no ground).

**After 01:07 (66.4 h on), a last quarter of an hour of real time**
- The upper row of home iron furnaces runs on solid fuel by robot (`lua/rowfuel.lua`); no furnace there lacks fuel now, only ore.
- 40 more guns at the far iron (49 there) and the southern oil (32) (`lua/thicken.lua`).
- **The labs' ports at (51,49..52) had stood without power** since the coal belt was turned: their pole (49,53) hung on no other. 468 black packs lay beside a loop that read none. `lua/joinpole.lua 49 53`; tank and distractor followed within two minutes. A gate says "off" and "no power" the same way on the loop's reading: look at the hand's status.
- One of the green taps carries red packs now, and the yellow port too (`lua/portset.lua`, `lua/tapset.lua`): red was the next to run out.

- **The iron ceiling was two yellow splitters**, (39.5,65) and (30.5,65), in the fast ore line: 8 ore a tile before them, 2 after, 20 of 32 furnaces idle, for hours. I had read "belt full" at the mine as "the belt is the limit". `lua/oreup.lua iron-ore -14 48 41 67` marks what carries ore for the fast kind; a quarter of a minute later all 32 worked. Compare the density before and after each splitter first.
- Two small drills into chests (`lua/coalbox.lua`) for the store's coal; ports by `lua/portany.lua`: belts and inserters on ring 1, plastic on ring 2; the furnace bench at (80,27) makes productivity modules now.
- A port's hand with two filters has only one number: red packs ran to 205 on ring 3 before I took the second filter out.

- **Ring 1's iron read 8 beside a trunk packed with plates.** A trunk joins a loop from the side and can use one lane only; that lane held 120 circuits and 130 copper plates, both exactly at their setpoints. `lua/trunkset.lua`: both to 60, and iron went to 160 in fifteen seconds. Setpoints on a loop share its lanes: the sum on the near lane matters, not each number.
- Black packs from two benches to five (`lua/swap.lua`, `lua/wiregate.lua`), copper plate to the store for the piercing rounds (`lua/tapany.lua ITEM N x0 y0 x1 y1` finds a place by a belt itself, as `portany` does by a loop).

**The last four minutes (67.7 h on): coal is the end of this base as it stands**
- Two drills dig 84 coal a minute and the base uses 92; 5,100 lie under one and 580 under the other. 26k more lie in the field under belts and labs (`lua/rich.lua coal 30 38 96 66`, `lua/drillroom.lua` finds no free place any more). Grenades (so black packs) and plastic (so red circuits, furnaces, purple packs) stop for it.
- The station's eastern eight boilers run on solid fuel, of which 600 lie in store and 20,000 gas behind it, so both coal taps now send the coal to the store (106,-15 and 54,56, each under 400). By day the sun carries all. A dark night with no coal has not been watched to its end: look at `lua/grid.lua` first.
- First thing to do next: clear the belts at (51..55, 45..49) or reach a new field; and let the western boilers take solid fuel.

- The last audit (67.9 h) says 623 of 623, not 641: 18 drills are gone from the old iron field at (-60..0, 60..120). It held 40 drills with no ore under them, so nothing that worked was lost. It was a raid from the south-west (18 drill wrecks, 40 biter corpses, 11 foes still about); 12 guns were ordered beside the 11 there; the far iron, western copper and southern oil were counted and are whole.

### What comes next
1. See how far the iron goes now that the splitters are fast; then express belts (logistics-3 is known) from the eastern iron. Before that, opening the steel tap (`lua/steeltap.lua`, 800) starved ring 1 within three minutes. It is at 200 now.
2. The outposts bleed: the far iron lost a pole and fifteen drills, the southern oil all its jacks, once more in the last hour. Cure so far: paste `far_1..4 far_guard far_mine far_mine2 farfast` and `of_1..6 of_pipe of_guard of_jacks` again; it takes a minute. Better: 20 guns more at each, and laser turrets, for which there is now power by day.
3. The colony at (-215..-178, 180..207) (8 nests, 12 worms, 56 units) under the builders' way west, and the one at (217..237, 150..178), as the southern one was done.
4. Plastic: 20,000 gas in the east and no coal for it. Coal is what the base lacks most now; the big fields lie at (360,-160) (3.9M) and (-240,-400) (2.4M), neither reached. Red circuits, electric furnaces and so purple packs all wait on plastic.
5. Coal at home: see just above.
6. `turn.lua` into the play, a second bench for productivity modules (purple waits on them), then quality-module-3 with the EM packs that lie on Fulgora.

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
| 52-54 | Fulgora: EM plant, superconductor, supercapacitor and the **electromagnetic science pack** researched; four EM plants work; 274 packs in its store |
| 54:20 | a hole of three belts in the southern steel line had stopped engines, structure, robots, all of it; closed (see below) |
| ~54:30 | **a rocket silo built on Fulgora** out of what the scrap yard keeps (lubricant from the heavy-oil sea, 200 electric engines); its first rocket stood ready soon after |
| 55:45 | the colony at (-245,180) destroyed (5 nests) by rows of 16-22 guns |
| 56:20 | **the western copper (1.75M under 16 drills, 500 belts) reaches the smelter**, days before the northern copper runs dry |
| ~58:40 | the nests over the western copper (6, a big worm) and the colony at the western edge (-108,-6; 6 nests, a big worm) destroyed |
| 58:35 | the Kite, mended by 15 rockets, flies out again with 1,000 magazines, no loss |
| 58:50 | **first rockets off Fulgora**: 594 EM packs, 1,200 blue chips, 474 structures, 528 red circuits aboard |
| 59:13 | **the Kite home unharmed; EM packs in the labs on Nauvis** (lightning collectors, 54 labs, a gated hand from the pad to ring 3) |
| 60:15 | third blackout, five game minutes; relit by tying station and base for one minute of daylight (`lua/tie.lua on`, then `off`). 64 more panels and 88 accumulators stand since |
| 60:35 | the southern oil field taken back: 4 of 7 jacks pump |
| 60:50 | the Kite home with 498 EM packs; **lightning-collector researched, 61:05** (1,000 EM packs in all, made on Fulgora, burnt at home) |
| 61:05 | dead reactor taken up, a port by the northern sea: **641 of 641 machines gated** |
| 61:20 | fourth blackout (coal face dug out); coal6 and coal7, 60 panels and some 100 batteries since |
| 61:35 | six lightning collectors made and standing on Fulgora |
| 61:55 | 53 of 58 builders lost in three minutes, hauling packs over a colony (below) |
| 62:20 | landing-pad-unloading-bay, then quality-module-2 and explosive-rocketry researched on the packs in store |
| 62:50 | the eastern gas main closed again after six hours locked: solid fuel, sulfur and blue packs come back |
| 63:55 | **the southern colony (96..121, 158..185) destroyed**: 8 nests, 12 worms, about 90 guns in three rows |
| 64:05 | **mining-productivity-3 researched** (2,000 packs, purple among them) |
| 64:30 | the Kite brings 1,000 red circuits and 800 steel from Fulgora; all 7 southern jacks stand; no ghost left on the map |
| 65:00 | braking-force-3, military-4, refined-flammables-2, elevated-rail within twenty minutes, once the store fed the loops directly |
| 65:20 | the far iron cut and the southern jacks lost, both pasted again; ring 1 without iron for ten minutes; magazines brought down from the Kite |
| 66:25 | logistics-3 |
| 66:45 | power back on the labs' ports: tank, distractor, two more in minutes |
| 67:00 | the ore line's yellow splitters replaced: 32 of 32 home furnaces work, were 12 |
| 67:35 | five black benches, 153 technologies |

47 rockets launched by 50 h, 57 by 56 h, 70 by 59 h, and 9 from Fulgora. Science made: red 22.9k, green 22.4k, blue 14.9k, plus black, white, purple, yellow in smaller lots.

## Order of what was pasted live since 12:48
Everything is in `out/NAME.fkp`; `python -m fk paste out/NAME.fkp @0,0 ghosts --sim`:
coal60, limits3, guards, of_1..of_5, oil3, of_pipe, of_jacks, of_guard, of_6, platform Kite + ship_floor, requesters, copper120, relief2, iron_in, plastic4, taps, shops, accus | (24 h, blackout) | cut of the coal grid,
grid1, grid2, grid4, grid3 | (30:21) | east_guard, coal3, solid, sulfur2, sulfur2b, chests, ship.fkp on platform-2 + the hub's wire, sulfur3, speed modules in 11 northern copper drills, lay17, feed, radars, fuel2, fuel3, floor fix |
Fulgora: yard_f, ring_f, scrap, keep_f, (second flight) keep2, holm | (48:40) solar_0..2, coal5, repairs by re-pasting ncu_belt, ncu_guard, farfast, far_mine, far_guard, far_4, raid1, of_guard, of_pipe, of_jacks.
(50 h on) solar_3..8 + solar_link, west_cu.py: wcu_bridge, wcu_a, wcu_b (a), wcu_ga, wcu_base; packtap, pierce; erf (rocket fuel in the east, second way into the silo) | wcu_ra0, ra2, ra4, ra5 (the colony), wcu_road_depot, wcu2_port, wcu2_pw, wcu2_g1, wcu2_g2, wcu2_mine, wcu_road |
Fulgora: flube, fshop, frfuel + lua/frf.lua, fsilo, fsilo_feed (fcirc drawn, not placed). (60:15 on) steelguard, pumpport + lua/retire.lua, coal6 (+ lua/coal6.lua first), solar_12..14, of_pipe again, coal7 (+ lua/coal7b.lua 1, 2; lua/drillbelt.lua 52 61 52 59 6), gasmain, sn_guard, sn_depot, sn_a, sn_b, sn_c, greentap (by lua/tapmake.lua), solar_15, solar_16; ports by lua/port2.lua: sulfur (88,32), electric furnaces (88,34), packs on ring 3 (51,50..52); lua/port2w.lua: red circuits (45,29). (a) wcu_b's two far ports, wcu_mine, wcu_gb/gc/gm belong to the first try, which was lost: do not paste.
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
- **54:20, all of the base idle and every gate content.** Three belts and one furnace gone at (71..73,80): the steel line. Rings showed every other item at its setpoint, so nothing looked wrong; the one item with *no* line in the ring's reading was the fault.
  Reading for a ring: look for what is missing from the list, not for what is low. `lua/makers.lua` (makers by status and first missing thing) showed it at once: ten recipes, one word.
- With no builders left nothing can be mended, and builders need steel. `lua/feedset.lua steel-plate 40` let ring 1's feeder put the store's steel on the loop; 25 game minutes later 40 builders stood.
- `pause ITEM x` with a word that is no number shut nine red-circuit makers (my slip, two minutes of real time). `on=N` gives back the setpoint: red circuits 50, structure 60, foundation 100.
- Western copper, first try (52 h): mine at y=216 inside the reach of a big worm (38). Lost. Second: y=230, no worm reaches it. Worms shoot guns, not belts or drills; what kills a mine is the units, and those stop at guns that have rounds.
- Builders fly straight, not along the road: a new colony under the diagonal took about 40 of them. `lua/peril.lua` says which robots fly near which foe.
- A port ghost that vanishes each time: a stage pasted with `force` over it. The guns of wcu2_g1 stood on the port's cells.
- A big pole feeds only the cells at its feet: ports need a medium pole beside them. Pasting a pole again cuts wires its stage does not name.
- **A hole in the Kite's floor cut its oxidizer** (underground pipes do not join over open space). The hub would not lay that one cell, neither would `revive`; `set_tiles` did, and one foundation was taken out of the hub for it. That is the one piece of the real run
  set by script; it was paid for from stock.
- The silo on Fulgora sent nothing until `use_transitional_requests` was on (the same fault as at home, a second time).
- Nests: what works at evolution 0.68 is 20-27 guns in one paste within 18 of the worm, at speed 1, with an open depot within 50 cells; the first wave dies and takes the biters with it, the second, pasted at once, stands. Then leap 9-12 cells. Six nests cost about 60 guns and 800 magazines.
- Fulgora's surface is full of my own accumulators; there is no 8x8 left for a pad. Packs go home instead, to 54 labs.
- **60:15, blackout three, of my own making**: 88 empty accumulators went onto the grid at night. An empty accumulator is a load of 300 kW; together 26 MW, more than the base has after dark. The station was pulled under its latch before its boilers caught, and dead hands feed no boiler.
  Accumulators are to be placed in the morning. The way back: `lua/tie.lua on` by day (a wire past the switch), wait for 400/400, `off`.
- What purple packs lacked was one thing after another, none on a board: rails (the ring's maker got crumbs; `rails.py`, a bench on the robots), bricks (setpoint 12, a furnace takes 10), plastic (no coal for the northern plant though it had 15,000 gas; `coaltap.py`). `lua/port2.lua` lays rails and bricks straight onto ring 2.
- `lua/audit.lua` counts the gates in the live game. 61:05: 641 of 641 machines read a wire or the robots' network, themselves or through every hand that feeds them, on Nauvis, Fulgora and both platforms.
- **Steel ran dry a third time, and this time the cause was looked for**: furnaces full, store empty, three belts gone at (76..78,80), biter corpses beside them. They came through a gap in the guns; `steelguard.py` closes it. Re-pasting twice had only hidden it.
- **61:20, blackout four**: two of three coal drills had run out while 48k lay under labs and belts. `lua/rich.lua` finds the richest 5x5 squares whatever stands on them; `coal6.py`, `coal7.py` clear the ground and dig there.
- A battery block pasted over buried pipes: `solar.py` knew the crude line's cells only down to y=98, and the field's crude stopped at (180,108). Its list of cells to keep off is longer now.
- **What killed the builders, found at the second guess.** Three chests with 2,500 packs were marked for taking up; every builder at home took three packs and flew to the nearest *empty storage chest with room*: the depots in the far west, straight over the colony at (-195,195). (My first guess was 40 repair packs in the store; they are gated off as well.)
  Cure: `lua/depotfilter.lua` gives each distant depot chest a magazine filter. And the ammo orders have a gate of their own now: outposts are served only while 40 builders live. 2,250 builders were lost in the whole run.
- **My own bench had locked the eastern gas**: `erf.py` put a request chest on the buried end of the gas main at (127,22). Crackers stood full, the tank at 2 %, for six hours; `gasmain.py`. A paste over a pipe's end says nothing.
- Loops fill with what no longer needs them: ring 1 carried 80 rails for ring 2 after ring 2 had its own port, and had no room for walls, rounds and coal, so black packs stopped. A setpoint is to be taken off when its reason goes.
- Two makers' gates may both be right and the packs still not flow: green makers were shut at a full ring 1 while the labs had none. Loops in series carry little; `lua/tapmake.lua` (loop to store) and `lua/port2.lua` (store to loop) let the robots carry between them.
- Nests, once more: a first row that only holds, a depot 25 cells behind it (`snest.py`, requests off once full), 20 guns kept back; when the enemy's units are down to a handful, the next row at once. The first try without a depot lost 27 guns for nothing: magazines came 110 cells.
- The iron line to ring 1 was one full lane of yellow belt with half its furnaces standing: `lua/upline.lua ... go=1` marks a whole line for the fast belt: 460 -> 839 plates a minute.
- What a loop lacks can come from the store beside it: `lua/portany.lua ITEM N x0 y0 x1 y1 px py` finds two free cells by a loop and puts chest, hand and gate there. Coal, processors, structure, yellow packs, steel each took one call and a few seconds, and each freed a line that had stood for hours. The best tool of the run, found in its last hour.
- When a master line breaks no gate shows it: with no ore at all every hand is merely "waiting". `lua/upstream.lua` walked the belt to the hole.
- A gate can starve its own source: the hand that keeps `iron < 800` in the store took every plate off ring 4 while the store stood at 0. A tap to the store needs a floor on the ring as well as a ceiling in the store.
