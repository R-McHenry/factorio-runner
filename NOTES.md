# one-patch (run 08): notes

**The point.** One ore patch per type, 330 to 440 tiles from home; everything is long-distance logistics.

## The start (python challenge/start.py .game/main)
- Seed 2608, starting area 4 (nearest nests about 600 tiles off), cliffs off, every natural resource off (`mapgen.json`). Biters on, Space Age on.
- `kit.lua` is the standard kit with one change: the three home oil wells are gone. It lays iron at 430,0 (12 M), copper at -420,0 (10 M), coal at 40,-420 (6 M),
  stone at 120,-340 (3 M), uranium at 330,-320 (1 M) and twelve wells at 60,430. Nothing else is on the map.

## How it is played
- `out/*.fkp` are written by `make_*.py` (`lib.py`: drawing cells; `base.py`: the site). Plans paste them as ghosts; robots build from stock.
- `lua/crawl.lua`, called by the plan every five seconds, is the far builder: it sends the kit's spider with what the far ghosts need. It is the player's look at the map, written down;
  it creates nothing.

## What the game did (saves, in order; each plan plays `from` the one before)
| save | plan | game time | what stands |
|---|---|---|---|
| `iron` | open | 0:29 | benches round the kit's three assemblers; the iron line, 430 tiles, 8 drills |
| `north` | grow1 | 1:03 | coal and stone on one line from the north (6 and 8 drills), 4th roboport ground |
| `metal` | grow2 | 1:21 | 24 stone furnaces each on iron and copper, the copper line from the west |
| `mall` | grow3 | 1:36 | the mall's west half: belts, undergrounds, splitters, inserters, long hands, assemblers, drills, pipe |
| `steel` | grow4 | 1:47 | iron mine at 28 drills, second iron smelter, 24 furnaces of steel, the mall's east half |
| `rg` | grow4 | 2:04 | red and green science (48 and 40 a minute drawn), 32 labs, eight pairs of circuit makers |
| `circ` | grow5 | 2:19 | the plant at 40 MW, second copper smelter, copper mine at 26 drills, a workbench |

| `oil` | grow6 | 2:52 | six wells, 350 tiles of pipe with one pump, three refineries, plastic, sulfur; guards of 14, 10 and 12 turrets at the mines |
| `blue` | grow7 | about 2:56 | blue science, 30 a minute (all three colours keep that pace) |

| `works` | grow7, second telling | 3h54 | weapon studies first, guards doubled, processing units, structures, concrete, second iron and copper lines, home's first stands |
| `rocket` | grow8 | - | the silo and its first rocket |
| `white` | grow9, 9b | about 10h | the first platform (`porch`), white science coming down: 32 labs on four colours |
| `ship` | grow11 | 19h08 | the freighter Swallow whole over Nauvis (908 floor, 16 guns), weapon studies at level 4, both ore mines on robot highways, about 200 carriers and 100 builders, 238 guns; kept in `saves/` |
| `mid3` | grow10 | 15h18 | second steel, logistic system, both robot yards standing but dark; `/tmp/saves` only, not named by a plan |

## What is under way (second job, from 24 December 23:04)
- **grow11** goes on from `mid3`: yards joined to the grid, 19 more stands of turrets round home (`make_ring4.py`, read from the game's own map), rocket fuel times nine and
  structures times three (`make_launch.py`), bricks beside the stone column (`make_bricks.py`), **robot highways**: a roboport every 45 to 49 cells along both ore lines (`make_highway.py`),
  the freighter (the toolkit's own Swallow, `spine/out/swallow.fkp`), then the ride to Fulgora with the kit's spider. Blocks are added at the plan's end; `tools/more.sh` resumes.
- Fulgora's works (`make_fulgora.py`) ran **free on a bench**: 5 packs a minute after two hours; the vault that teaches recycling was taken down by the spider on a bench too. Neither has been played for real.
- Saves are lost with the machine: `mid3` depends on the whole chain start, open, grow1 to grow10. Tools that lived in /tmp are kept in `tools/`.

### Flights and rehearsal (all FREE, in `.game/eye` and `.game/look`; nothing here counts as played)
| Swallow, weapon studies at | round trip 1 | round trip 2 |
|---|---|---|
| level 2 | reaches Fulgora, 9 of 16 turrets and 130 floor lost | - |
| level 3, 40 spares | home, 3 collectors, 11 turrets, a cargo bay lost | - |
| level 4, 10 or 40 spares | 1 to 5 turrets, mended | fails: collectors gone, no fuel (lost once) |

So the plan waits for damage 4 and speed 4 and carries spares (`own` in `make_cargo.py`). `ride.plan` (cut from grow11 by `make_ride.py`) rehearsed boarding, the drop, the camp,
the works, the vault and trips 2 and 3: **54 electromagnetic packs lay in the chest on Fulgora two game hours after landing.** A silo weighs 10 t and cannot be flown,
so trip 4 brings engines, pipes and rocket fuel and Fulgora builds its own (`make_fsilo.py`). It did in the rehearsal, and **200 packs came down on Nauvis's pad at about 21h40** (six and a half game
hours after the start of the rehearsal). Two things the rehearsal taught: a ship sent off again with little fuel and holes in her floor is lost, so every stop waits for `carbon>60` (carbon only piles up
when the fuel plant is full) and `own` carries 200 floor; one round trip can cost 146 floor, 9 guns, 2 collectors, 2 crushers.

### Robots were the bottleneck (played, 15h18 to 15h45)
Fifty carriers served 26 yard cells 90 tiles away, all asking at once, and nothing got its full set. `lua/asks.lua off` rests the cells that can wait; the two hand benches by the stores make
the first robots. A stale order for 2,237 cables had also held every carrier (`lua/cancel.lua`). A frame takes 2 batteries: 70 make 35, and a plan waiting for 36 waits for ever.
The first yard's west half lay outside every robot network (its port, -37,114, was a ghost with no port in store): ports come before robots. And a first telling lost the iron mine at 15h50
(26 of 28 guns, half the belts) while the home ring took every gun, so the present telling (from 15h18 again) puts the iron highway and 40 bench-made guns first.

### What grow11 taught (played, 15h18 to 19h10)
- **Order**: ports, furnaces, repair packs (25 red packs of study first), guns, chests; floor last. The other order lost the iron mine, twice.
- The spider's own requests, out at a mine but inside the highway's network, took half the carriers: it asks at home only now (`crawl.lua`).
- Builders carry two magazines a flight, 400 tiles: a drill, an electric furnace and a maker at the iron mine press them on the spot (`mine_rounds`).
- The second steel works' feed belt ran on into its output: 9,500 coal in the steel chests and 24 furnaces idle for hours. One belt cell taken out gave 90 steel a minute (`make_steelfix.py`).
- Two hands between two labs, one of them unfiltered, passed purple and yellow back and forth for ever; filtered, 20 labs worked instead of 8 (`labhands.lua`).
- A floor drawing pasted over floor still waiting doubles the ghosts, and the hub asks for both (`dedupe.lua`).
- A chest that is shot loses what it holds: the ship's parts were lost once with the bench's chest. Guns stand southeast of the benches since.

### The night the lights went out (played, 20h20)
- The kit's 100 uranium fuel cells were burnt by 20h20 and nothing here makes more. A first telling went dark for good at about 20h35; the present one stands fourteen boilers and 28 engines by the
  lake before that (`make_power.py`, `out/steam_home.fkp`: 25 MW on the coal belt's end, stored coal and rocket fuel on its other lane). **Look at `lua/reactor.lua` before trusting a kit's plant.**
- The coal mine (40,-420) has no robot highway: a raid at about 20h30 took 11 of 14 drills while the spider was off duty waiting to board, and with it steel, plates and gears. The spider rebuilt it
  with ten more guns (18). A highway to the north (nine ports) is what is missing.
- A hub's lot of 50 never leaves a store that stops at 40: `lua/mincut.lua` lowers the lots.

## How to look
- `python look.py grow6 1`: the last look a play recorded, and what it did. `now.sh` loads the newest state into a second game, `lk.sh lua/idle.lua` asks it why machines stand.

## What went wrong and what it cost
- **A plan line that calls Lua costs a second of real time at hour 15** (the toolkit reads the whole world round every action, and saves a checkpoint a minute): nineteen such lines a game
  minute held the game at 200 updates a second. One combined line (`make_beat.py`) twice a minute: 500 to 900.
- Rocket fuel from light oil alone stops when the petroleum backs up. Solid fuel out of petroleum and only the makers on light oil keeps the refineries turning.
- Chests that take ore from a line filled up (2,400 pieces each). Ordering one out sent all forty robots carrying ore two at a time for half an hour, and nothing was built.
  `lua/bar.lua` sets a bar on such chests from the start; do not order out a full chest.
- A logistic chest is the scarce thing until advanced circuits: 10 requesters, 10 passive, 10 storage, 1 active. A ghost that waits for one stops a plan at `ghosts <= 0`.
- `research A B` adds to the queue; it does not move A before what is running. `lua/research.lua` sets the queue anew.
- A pole pasted without a wire to the net stays dark: `wire_poles` now refuses an empty list of poles to join.
- Everything a stage needs has to have a maker before the stage: furnaces, bricks, cable and pipe each stopped a stage once. The workbench (`make_silo.py`, five plain
  chests, one assembler, `recipe` and `carry` lines in the plan) makes odd lots without a requester chest.
- A lane with one cell missing (-49,-31) starved green science for an hour of game time; `make_*` now prints the gaps of a lane when asked (`cells_of`).
- Chest output of a mall slot is held by a network count: a slot at its limit gives nothing out, so an odd lot must not be made in a full slot.
- Refineries and chemical plants cannot even be made before the first crude is pumped (a trigger study): wells first, chemistry after.
- **The first telling of grow7 and grow8 is lost to biters.** From 3h20m groups of small biters (evolution 0.14) wore down 24 turrets at the two metal mines, eight gone by 3h51m; by 4h30m both
  mines were gone, by 5h10m the west smelters and green science. Nothing told the plan: it waited for concrete. Now: `lost.py` lists losses by the minute, damage and firing speed are studied before
  advanced oil, six turrets a stand in place of two, and construction robotics early, since dead pieces leave no ghosts before it.
- A water line drawn over an underground pipe is no joint: the refineries stood dry the moment they were set to the advanced recipe (`make_oil.py`, two cells of pipe at 19,67).
- A bench's hand keeps the last job's item and blocks the next: `lua/bench.lua` orders such a hand up and puts its ghost back.

## The second blackout (22h03, stepped back to 20h10)
The coal steam plant (14 boilers, 28 engines) held the base from 20h00, but its coal comes from one mine at (40,-420),
beyond every robot net and reached only by the spider. In the first telling the mine was overrun at ~20h30 and again at
~21h30 while the spider was off duty; its poles were cut into dark islands, the store ran from 9,750 coal to none, and at
22h03 all boilers were empty: power 0, robot ports dead, and so the requesters that could have fed rocket fuel dead too.
Cause: the one power source hung on an outpost held by one repairer. The run was stepped back to 20h10. There the
spider stays on duty, ten more guns are asked for the mine, and the robot highway to the mine (way_coal, 9 ports) comes
an hour and a half earlier. The voyage waits for that highway.

### After the step back (played, 20h10 on)
- 20h15: the spider met a raid on the march at (4,-307) and died: it has no shields and no weapon. `walk2.lua` is the far builder with two rules more: it does not set out while ten or more
  biters are within 60 tiles of its road, and it turns home when hurt or when a dozen are near and few guns are. It mended the coal mine by 20h32 (14 drills, 18 guns).
- 21h11: the highway to the coal mine stood, 9 ports. Its own robots mend the mine since.
- 21h10 to 21h27, first telling: a third blackout. Nine empty ports filling their buffers (100 MJ each) and the reactor gone cold put demand over the plant's 25 MW; the boilers are fed by
  electric inserters, so a dip starves them beside full belts. Stepped back to 21h02 and shed load: iron mine 62 to 8 drills, the labs (31) taken down, three yard cells
  off. Demand fell to 11 MW. The iron cut went too deep (processing units fell from 9 to 3 a minute, and a rocket part takes one), so the drills were put back at 22h44.
  Worth doing next time: burner inserters at the boilers.
- **21h39: the spider launched to the freighter; 21h51 it stood on Fulgora.** 22h06: ports, rods, chests and landing pad stand there; recycling researched from a broken vault.
- Trips 2, 3 (half) and 4 were loaded together; she waited only on rocket parts, about 50 processing units a rocket.
- 23h15: trips 2 to 4 unloaded; the works, the scrap line, the steam plant and the makers stood within minutes. Fulgora made its own recyclers (14) and, with pipes made on the spot,
  its own rocket silo; its first rocket was ready at about 23h45. Holmium plates and the first electromagnetic plants followed by 23h52.
- An ice melter was missing from the works after the first paste, neither standing nor a ghost, and the whole holmium chain stood dry; pasting the works again put it in.
- 23h38, first telling: a fourth blackout. The coal mine was hit again and its trickle did not keep the boilers. The ship, with no rounds from home, was eaten down from 220 platform tiles to 74.
  Stepped back to 23h36: 279 rocket fuel in store now go to the boilers through a requester on the coal belt's empty lane, 8 more iron drills came down.
- A round trip Nauvis-Fulgora costs about 1,270 rounds; she makes 12 a minute. Leaving with 850 was too few (next section).

### The end of this job (25 December, 01:20)
Three tellings of the last hour were played; the plan as committed (`grow11.plan`) is the last one.
- Telling with a departure at 850 rounds: the freighter reached Fulgora with 144 and lost ground there, 13 a minute (no metal asteroids in that sky). **34 electromagnetic packs were made by 24h11,
  90 by 24h20.** It was stepped back to 23h36 because she would have been lost with the packs.
- Last telling: she leaves at 1,350. She sailed at 24h43, took 200 packs aboard at 25h01, was back at 25h13 with her last rounds, and **the landing pad at home held 198 electromagnetic science packs at 25h22 (played, not rehearsed).**
  None is researched with: there are no labs standing. The run stopped at about 25h30; that state is `saves/packs.zip`.
- Home is a shell of what it was: 24 iron drills, no labs (all 31 were taken down to save power), processing units at 0 a minute, so the silo stands at 31 of 50 parts.

**What comes next**
1. Power at home first: burner inserters at the 14 boilers, a second guard and repair stock at the coal mine (40,-420), then the uranium patch at 330,-320 for fuel cells (the reactors stand cold).
2. Why the processing units stopped (the cells at -11,123, -22,132 and -9,57 were switched off and on again several times: `lua/asks.lua`), then the iron drills (`out/mine_iron2.fkp`) and the labs.
3. Rounds for the ship: Fulgora has iron plates in store; an assembler there and its own silo can load her for the way home. Rocket fuel is the scarce part there (63 were sent, one rocket takes about 45).
4. Packs home every trip, then the techs they open; Vulcanus is the next planet.

## Third job (25 December, 01:20 to 01:22): why home was dying (played, 25h34 on)
- Processing units stood at 0 because **copper plates and plastic were at 0**: 53 of 56 copper drills were backed up and 71 furnaces had **no fuel**. The coal mine was down to 4 of 14 drills.
  Meanwhile iron ran into steel: 14,752 in store.
- The mine's repairs had stood as ghosts since the raids although everything was in store: `way_coal` had a **gap of 55 tiles** between its ports at y -297 and -352 (robots cross 50), so the
  two ports at the mine were a network of their own with no robot in it. The earlier line in these notes that "its own robots mend the mine since" was wrong. This is behind the fourth blackout too.
- `out/way_coal_gap.fkp`, one port at 7,-325, was pasted at 25h52. By 26h02 all 14 coal drills stood. The coal did **not** reach the copper furnaces in this job: see the next line.
- **Do this first:** 25 belt tiles along y -100 (x -111 to -89) and 14 furnaces near them were lost to a raid and stand as ghosts; behind them 72 furnaces have no fuel while the
  coal belt stands full. Not looked into: why robots do not build them (see whether a powered port reaches there, and how many belts are in store). The run stopped at 26h17; that state is `saves/packs.zip`.
- Gun turrets are at 0 in store and 10 are still ghosts at the coal mine: make turrets next.
- **Next:** see that the coal reaches the copper furnaces and processing units rise; turrets; then the ship's rounds and the labs, as in the list above.
