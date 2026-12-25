# Run 07, train-design

**The point of this run:** one kind of cargo train that can carry anything. Every pickup stop is called `Load`; every train has the
same timetable (`Load` until full, then `Depot`) with two interrupts: **Deliver** (whatever I carry, go to `Drop [that item]`, by the
wildcard signal) and **Refuel** (below 25 coal, go to `Fuel`). Stations tell each other over radars what they want: a Drop puts "trains
I can still take" on the radar wire, a Load opens only when a full load waits AND somebody wants one. No train is assigned to a line.

## What stands in the real run (`.game/main`, from the kit, ghosts and robots only)
| stage | script | game time | what |
|---|---|---|---|
| 0 | `s0_opening.py` | 0:18 | reactor, three roboports, burner pits, eight robot-served benches |
| 1 | `s1_plates.py` | 1:11 | electric mines, 24 iron and 12 copper furnaces |
| 2 | `s2_steel.py` | 1:30 | steel, stone, nine labs, benches of four for red and green |
| 3 | `s3_research.py` | 1:54 | railway known |
| 4 | `s4_trains.py` | 2:15 | signals, circuits, big poles known |
| 5 | `s5_line.py` | 3:53 | the first line whole (1,475 pieces): depot, fuel stop, tee, iron mine, smelter of 48 |
| 6 | `s6_first_trains.py` | 4:16 | two trains running by themselves; eastern iron smelted |
| 7 | `s7_parts.py` | 7:10 | home oil works (plastic, sulfur), parts for the way east |
| 8a | `s8_east.py nest` | 8:07 | the nest on the way (5 spawners, 3 worms) cleared by turret stands the spider sets up |
| 8 | `s8_east.py` | 10:13 | the line to the far copper (1,596 pieces, 560 tiles east), a second copy of the smelter block for copper |
| 9 | `s9_blue.py` | 10:20 | four trains; the spider's mending round |
| 10 | `s10_works.py` | 12:55 | the blue works on the line; its copper comes by train, its iron off the smelter's belt |
| 10b, c | in `s10_works.py` | 15:07 | 984 blue packs in the last hour |
| 11 | `s11_rocket.py` | 21:01 | the benches moved to the line (two quads, one bench); space works (processing units, low density structure, rocket fuel) |
| 12, 13 | `s12_district.py`, `s13_power.py` | 25:50 | power (13 more coal drills, 14 boilers, the reactor's spent cells out by a hand), posts, arms block on the plate belts, the spider learns rockets |
| 14 | `s14_north.py` | 32:47 | the northern district by train: Load steel and Load coal on one branch 460 tiles from home (854 pieces) |
| 15 | `s15_silo.py` | 33:01 | the tee to the northern district joined (save `s15a`) |
| 17 | `s17_order.py s15a` | 38:49 | depot yard, laser posts, big stands, the silo (`s17f`). It calls the pieces in `s15_silo.py` and `s16_space.py` |
| 18 | `s18_oil.py s17f` | 41:29 | seven far wells (980%) piped 470 tiles home; both refineries now run flat out: 1,900 crude a minute instead of 430 |
| 19 | `s19_power.py` (below) | 43:40 | builders back in their ports, solid fuel from light oil for the boilers, **coal by train** (`Drop coal` and `Fuel` on one track) |
| 20 | `s20_ship.py live starter` | 46:51 (given up) | landing pad, starter pack, first rocket: the platform "Ring" is in orbit; 50 foundations followed (`s17h0`, about 47:00) |
| 21 | `s21_fire.py s19f all`, then `ring`, `ports`, `whole`, `ship` | 45:57 to 55:43 | flamethrower turrets in a crude pipe round three sides, roboports eastward, platform "Ring" in orbit at 53:52 and whole at 55:43 (`s17h2`) |
| 22 | `s22_walls.py s17h2 all`, `s22c0 energy`, `s22e0 wells`, `s22c bridge`, `live forts` | 55:43 to 62:17 and on | the last hours a second time, in the right order: see "Hours 55 to 62". `logistic-system` learned with space science at 56:22, production and utility science from 60:00 |

**The line of saves that counts:** `s15a` > `s17a..f` > `s18a..d` (41:29) > `s19a, b, c, g, e, f` (43:40) > `s21_fire.py` `s21m` > `s21a` (45:57) > `s21c` (50:48) > `s21d` (52:29) > `s17g`
(53:52) > `s17h0, 1, 2` (55:43) > `s22_walls.py`: `s22a` (55:57) > `s22b0` (56:19) > `s22c0` (59:12) > `s22e0` (60:11) > `s22c` (60:15) > `s22k2` (61:00) > on. Everything else in these files
was tried and given up: the platform of 46:51 (house fell 49:55), the eastern mine rebuilt at 55:58 to 62:20 (`s21e..k`), and four other orders of the hours after 55:43.

Stage 19 is a chain of small steps, each `python s19_power.py SAVE STEP`: `s18d split`, `s19a solid`, `s19b staff`, `live parts`, `s19c coal`
(from there it goes back to the save `s19c`, on purpose), then `_r.py`'s one-off repair of the fuel chest (now in the drawing), save `s20a`, `live shop` (two more
quads out of two requester chests that did nothing), `live iron`.

Stages 15 and 16 were first played in another order (silo at 36:34, a platform's hub in orbit at 37:59, 50 foundations sent up at 38:22) and that
branch was given up: the guns had run dry and home fell. The game that counts goes `s15a` -> `s17a` ... `s17f` -> `s18a` ... `s18d` -> `s19a` ... `s19f` -> `s20a` -> `s17g`, `s17h0` ...

## Works on a free bench (scratch copy of the same map, `.game/scout`, items free)
- `lab/bench.sh`: two items, two Loads, two Drops, three trains; both Drops filled to exactly two trainloads, then all trains went home.
- `lab/bench_town.py`: the whole first line: 48 furnaces, 783 plates a minute with two trains, refuelling by itself.

## The railway, piece by piece (what can be used again elsewhere)
- `railkit.py`: a turtle that lays rail; `layby(k)` (k stopping tracks beside a lane), `tee`, `loop`, `lane`, `station(nose, item, "load"|"drop")`,
  `fuel_stop`, `cargo_schedule`, `train`. A station is one call: chests, hands, poles, combinators, radar. Options that later bays needed:
  `unload=False` with provider chests (what comes is the robots' own at once) and `cab_left=True` (combinators on the other side of the track,
  for a bay with a neighbour on its right).
- **Demand**: `Drop` puts "trains I can still take" on the radar wire (item count) and "trains on their way here" is taken off again; `Load` opens
  for as many trains as full loads wait, and only if somebody wants one.
- **A bay can change its trade.** `s15_silo.py`: the home depot became `Drop steel` (`bay`), the plate `Load` became `Drop plastic` (`plastic_bay`:
  chests upgraded where they stand, hands turned). The drawing the guard mends by must change in the same step (`town1_now`), or he puts the old one back.
- **Depots need a limit of one, and there must be enough of them.** Without the limit idle trains queue on the lane and shut loaded ones in
  (33:58). With too few, an empty train rests in a Drop and the loaded one behind it waits for ever (38:20). `net3.depots` is a yard of four bays on a
  stub: rails, signals and four names, no power, no guns. Rule: depots >= trains less one.
- **A tee whose way out is shorter than a train** must end in a chain signal, not a rail signal (`tee(short_exit=True)`): a train that waited there
  stood across the junction and stopped both lanes for twenty minutes.
- **One track, two stops: `Drop coal` and `Fuel`** (`coal_drop` in `s19_power.py`). The coal train feeds the fuel stop, the smelters and the boilers from one bay; it
  took the place of the old fuel stop and needs no rail of its own. Three rules, each learnt from a standstill in the real game (44:08 to 45:00):
  1. the locomotives need a chest of their own that no belt drains, or an empty one waits at `Fuel` for coal while the coal waits behind it;
  2. no unloading hand may reach a locomotive at *either* stop: a hand that picks from the track takes the fuel out of a locomotive as gladly as coal out of a wagon;
  3. seed that chest by robot before the first train comes.
- **A Load nobody asks from is not proof that it works.** `Load coal` stood ten hours with its mine unconnected (27 belts missing between the drills); its `Load` only
  stayed shut, which looks just like "nobody wants coal". Look into the chests when a station is opened.

## How to play it again
`python -m fk sim start --kickoff --folder .game/main`, then in `challenge/`: `python make_plant.py`, then `s0` to `s6` in order (each
loads the save of the one before; all of it takes about six minutes of real time), `s7` to `s15` the same way, each with the name of the save it starts
from as its argument (its last lines list them), then `python s17_order.py s15a`. `.game/scout` is the same map for benches.
`python s17_order.py live STAGE` goes on with the game as it stands. `lab/see.sh pulse` (stock, trains, silo, research), `guns`, `bots`, `foe`,
`lab/map.py x0 y0 x1 y1` and `lab/trace.py` show the real game.

## Fair play
Ghosts, robots, the kit's spidertron and orders a player can give from the map. The benches' recipes are set by the script while it
plays (`Workshop` in `run.py`), as a player at the screen would. When a recipe changes, what the machine gives back goes into that bench's chest.
Nothing is created. Nothing is drawn on ground that has not been seen: the spider walks a route first.

## Learned
- **The spider's robots**: walk off before they are back aboard and they run dry and crawl after it for hours (14 of 19 robots were 400
  tiles away, at no charge). `Spider.crew_in` waits for them. New ones come out of a home roboport that is lifted and put back.
- **Re-laying a whole drawing undoes later changes**: the mending round renamed the works' Drop back to `Depot`, and trains with copper had
  no path. Mending now lays only what is missing (`mend.patch`), from a drawing that is kept current (`works.town_now`).
- **Expansion parties, not raids, are the danger**: at 10:30 a party settled beside the copper smelter and its nest ate 217 pieces in an
  hour. `guard.py` looks every six minutes for spawners within 62 tiles of the line, strikes them with turret stands and then mends.
- Home's own iron field under the drills was empty at about hour 11. Taps off the works' belts now feed the robots' network.
- A cell that hands cable directly to the circuit machine (`GreenCell`) gives a circuit a second; belts and plain hands gave 0.86.
- Hands put items on the far lane only: a Drop's two wagons need a belt each, joined head on from both sides, or it gives half a belt.
- Loading chests need a bar (12 slots), or the first chests on the belt hoard and the last wagon waits.
- A train that joins a group takes the group's old timetable: after changing the timetable, no old train may be left.
- A splitter drawn over a running belt is refused without a word: lift the belt first (`Run.splice`).
- A medium pole reaches 3 tiles: a station's radar and outer combinators need one of their own.
- Benches must never wait for an inserter that a recipe competes for: they all stood still, each lacking the hand the others should make.

### Guns, robots and power (hours 21 to 36)
- **Rounds before everything.** Three times the northern or southern guns were empty when the raid came, each time because steel had gone to
  something bigger (the silo takes 1,000). Rounds, rockets and repair packs are now a standing order of every stage (`SHELF`).
- **What stands together shoots together.** Posts of six guns fall one after another to a wave of fifty. Four stands of 24 (`stands`) with
  six lasers each beside them held from 34:46 on.
- **Look where they walk** (`lab/trace.py`): all raids that broke through used one gap, x 60 to 140 in the south, that had no gun at all.
- Laser turrets cost no carrier. Two battery plants round one requester chest give 30 batteries a minute, a post of six every three minutes.
- The spider with rockets clears a nest of up to about 20 spawners and worms with 16 guns beside it, and needs 250 rockets for it. A nest of 25 cost two spiders.
  It must be whole when it goes: two were lost on a second trip with 750 of 3,000 health.
- **All builders were in the spider's trunk** when the smelter was raided at 34:30, and nobody was left to mend it. New robots, and those that come back,
  now go into the air by themselves: a storage chest with a filter and a hand into the roboport (`hangar`).
- **A bench's request list must be short.** For quick recipes they asked for 2,000 of a thing; every change of recipe sent it there and back, and 47 carriers had no
  free hand for rounds and rockets. Now at most 200.
- Four machines round one chest share a big recipe's parts and none gets enough: the silo is made on the single bench.
- The reactor stopped at 50 spent cells: they need a hand and a chest. Steam from coal dies in a spiral when the drills on the coal slow down.
- Two goods in one requester chest need a filter on every hand that empties it (coal jammed the acid plant for ten hours).
- Oil with advanced processing needs cracking for light oil too, or the refineries stop when its tank is full.

### Hours 41 to 48
- **Power went out three times for want of coal, not of boilers** (41:52, 42:29, 44:15). 13 MW of boilers stood on a seam with 9 of 23 drills left; lasers and radars take 6 MW
  standing still. What helped: solid fuel on the other lane of the boilers' belt, then coal by train on both halves of the coal main.
- **The house had one builder in the air** while 17 lay in the bench's chest and ten rode in the spider: nothing drawn was built for an hour. `defence.staff` now carries what comes
  off the bench into the ports. A script that switches a hand off must switch it on again even when it is killed.
- **What the spider carries counts as stock.** The network said 29 pipes, all in its trunk, so the bench made none and thirteen gaps stayed open.
- The far wells hang on one line of big poles: one pole gone (189,138) stops seven jacks. Eight guns stand there now.
- The eastern iron mine fell at about 45:10 with 1,300 rockets in store. An hour later there was not a plate made.

### Hours 55 to 62, and what they cost
What a game really did, in the saves named above. The first try of these hours ended dark at 61:30; so did four others. What the last one does differently:
- **The timetable.** `Load` waited for "full"; with 8,000 plates as a trainload, 7,437 steel lay an hour under the threshold and two trains stood for ever half laden at mines that had died. Now every
  train leaves full *or after a minute without new cargo*, and one trainload is 4,000 of anything (later 2,000, then 1,000, to bring in what dead stations still held). It is one change in one shared
  timetable, and five trains started at once: iron 900 a minute, 7,400 steel home in twenty minutes. The Load's threshold must never exceed what the mine can still give.
- **Close the ring before anything else.** One pipe piece at (85,75) lay in the two tiles between two roboports' reach. Eight flame turrets behind it were dry for ten hours, and that is where they came in.
- **An outpost costs more than it gives once its attackers outnumber its fire.** Every try to mend the eastern iron mine and the copper smelter ate 45 to 70 builders, one flight after another, and then nothing
  at home was mended either. `cut` draws a border at x 255: the outer roboports are lifted, nothing beyond is drawn again, trains use what stands until it falls.
- **Turrets set up dry beside a camp die before the crude comes.** Fire creeps: pipe first, each group within thirty tiles of the last.
- **Walls ate builders too**: they fly out to mend stone in front of the biters. Broken stone is now left, and no repair packs are made.
- **A blackout without an enemy** (three times, 60:30 to 62:00): the wells had run down from 980% to 240%, then one big pole at (181,233) fell outside every roboport. Now: roboports down the line, two poles
  where there was one, the last corner of the home coal on the boilers' belt, 60 panels, and no more lasers (160 of them draw ten megawatts).
- **Carriers were lifting copper cable.** A cell of two cable machines and one circuit machine round robot-fed chests (`cells.py`) took circuits from none to 2,000 in store and *a third off the power bill*,
  because 170 robots stopped flying cable.
- **Chests that stood full unseen**: the works' lines ended in two chests with 1,084 circuits and 1,000 advanced circuits, outside every roboport's orange square. One roboport at (107,-32) joined them.
- **Research picks what packs there are** (`choose`): in a fixed queue eighteen labs waited hours for a pack nobody had.
- **A recipe set on "all assembling machines" also hits crushers** (their type is the same): that cost the platform its first hour. Set by name.
- **No builder in the air, hundreds in store**: an order to a port needs a builder to carry it out. A requester that asks and is told to forget sends them to the hangar's filtered chest (`wake`).
