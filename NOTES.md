# Run 09, spaghetti

No master plan. One design, `noodle.fk`, only ever gets longer: each "day" (`days/NN.*`) drops machines where there is room and the router
threads their strands through what already stands. Nothing old is moved to make space.

## How it is made
- `days/NN.fk|py`: what each day adds. `more NET: a -> b` lines add ends to a net that several days share. `write.py` joins them into `noodle.fk`.
- `grow.py`: compiles the noodle from the last day's layout (`out/sNN.fkp`), strand after strand; `make_sNN.py` one day; `--keep` retries only what failed.
- `plan_sNN.py` writes `sNN.plan` (bench changes come from `hop.py`). Play: `python -m fk sim play sNN.plan --folder ../.game/main` in order, s01 on.
- `lua/limit.lua`: sets a hand's stock limit, as a player does in its window.

## Real game (robots, kit only, nothing created)
Every row was played by a headless game, each step from the save of the one before.

| save | game time | what stands |
|---|---|---|
| s01 | 0h12 | kit reactor, 10 burner drills, 3 benches, lab; automation known |
| s02 | 0h35 | 5 benches made 12 drills, 14 assemblers, 80 hands, 300 belts |
| s03 | 0h45 | 11 electric drills, second iron and copper rows, first knot (belts, hands, assemblers, drills) |
| s04x | 1h35 | green science, first steel; labs still short |
| s05x | 2h29 | 9 labs, fourth iron row, bricks, knots kc kd ke (pipes, poles, guns, plants, refineries) |
| s06x | 3h29 | oil, plastic, sulfur, engines, red circuits |
| s07x | 4h09 | fifth iron row, more circuits, 8 more labs; blue science from 3h45 |
| s08x | 4h59 | advanced oil, lubricant, acid, 2 makers each of electric engines and blue circuits, 32 turrets; nothing wanting |
| s08w | 6h59 | two hours of study: 40 technologies, 15 packs of each colour a minute |
| s09a | 7h06 | sixth iron row, second steel row, fourth copper row, structures, rocket fuel, concrete |
| s10a | 7h53 | rocket silo known at 7h56, landing pad pasted at 8h08 |

| s10d | 8h41 | the pipes cleared of crude, structures and rocket fuel in store |
| s11a | 8h51 | the west field: 16 drills, two iron rows of 12, three ports out to it; two more makers of blue circuits |
| silo | 10h17 | the rocket silo, made by a bench out of what robots brought; the pad stands |
| s12a | 10h36 | the far east mine, ordered (32 drills, three furnace rows, a steel row); robots still at it at 11h |
| s12x | 11h20 | the east mine runs, 50 furnaces fed; first rocket up, the platform "tangle" stands over Nauvis |
| s15m | 12h41 | copper from the north, coal by its own road to the east, three ports north; iron 860 a minute after an hour at 2 |
| s16b | 13h28 | ten electric furnaces for steel (110 a minute), nineteen guns round the north furnaces |
| s17a | 14h28 | the station works: white science, 740 packs in the hold; the workshop without belts (`shop.py`) |
| s18 | 16h31 | space-platform-thruster known (white packs from the pad), the military packs come by robot |
| s19 | 18h17 | planet-discovery-vulcanus known at 16h45; the ship's hub ("meatball") stands, its machines on it, a third of its floor missing |
| s22r | 22h16 | the ship whole (651 tiles, 186 pieces, one engine), 26 rockets up, 89 construction robots |
| s26a | 23h36 | six boilers and six turbines on the copper furnaces' coal belt: the kit's hundred fuel cells were all but burnt |
| s26go | 24h20 | the ship loaded: the kit's spidertron, 42 robots, a camp in pieces; two and a half minutes of flight |
| s27a | 24h40 | **Vulcanus**: three pods down, the ship home again; the camp stands (acid, solar panels, roboport, landing pad) |
| s27b | 25h to 27h | tungsten ore and stone out of volcanic rocks, calcite by drill, carbide, the first foundry, a big mining drill, tungsten plate, **metallurgic packs** |
| s27y | 30h | planet-discovery-fulgora and research-speed-4 known; the ship loaded for its second trip (1,050 steel, 260 blue circuits, a rocket's parts) |

The makers of `s09`/`s10` hung for 40 minutes of game time on four faults of mine (see Learned: reach, shore, crude, strays).
Day 12 was played twice: the first paste was refused whole (the ground out there was not generated) after 425 pieces had been taken up.

## Plays taken back
A play that went wrong was left and the game taken up again from an earlier save of the same run (nothing was created):
- 12h55 back to 12h41: a raid took 478 pieces of the unguarded north. Guns first, then the same day again.
- 14h44 back to 14h28: blackout. The reactor's slot for spent cells was full (see Learned), no power, no robots to empty it.
- 20h04 back to 18h17: raids from the north-west, where not one gun stood: 1,488 pieces lost, the pad and a port among them. A ring first.

- 23h36 back to 22h16: every construction robot dead. They carry all rounds and all `carry` orders, and guns under fire far in the west ordered more each ten minutes.
- 25h17 back to 23h16: blackout. The kit's hundred fuel cells were burnt, nothing makes new ones. The coal plant first, then the same flight again.
- 27h24 back to 24h20: the ship shot itself empty waiting over Vulcanus. Now it drops its pods in the minute it arrives and flies home.

## Drawn only
- `days/16.fk`: a plant for explosives, a plate store by the workshop (pasted, never used for anything).

## Borrowed
- The ground beyond my own chunks (`ground12.txt`) comes from keystone's survey of the same map. The station's cells (crusher, maker, collector round a hub) are the toolkit's
  `spine/lantern.fk`; where they stand is mine.

## Learned
- Ask nothing of an old strand that a new one can do: new ore to new furnaces is a net of its own.
- Two nets on one furnace belt (ore, coal) must be routed together; two packs on one lab belt too.
- Poles are not in the design: they are carried from the last layout by hand.
- A paste over a standing belt does not empty it. A belt that changes its net keeps the old items and stops the new strand; a pipe keeps its old fluid (sixteen water pipes full of
  crude stopped every refinery three hours later). `grow.py` now orders out whatever changes its net, before the paste.
- A paste puts every hand's stock limit back to the drawing's: `common.py` LIM goes after each one, or a wait on "have 112 undergrounds" never ends at a shelf of 100.
- A roboport builds 55 cells away and not one more; `grow.py` keeps strands inside that.
- A pump one cell out in the lake is refused without a ghost and without a word.
- `when built X` with one piece that can never stand makes the play crawl: it looks again every tick.
- Two compiles at once write the same files. One at a time.
- The home iron (280k) was gone at 9 hours: look at `lua/ore.lua` before the rows starve, not after.
- Long straight belts are drawn by hand as a module (`east.fk`, `north.fk`); the router gets the tangled ends.
- Paste with `force` where no one has been.
- Steel lying on a belt is steel: four hundred plates lifted off a full belt broke a lock in which every bench wanted fifty.
- `carry ... out` of a reactor takes from the fuel slot unless told `--inventory burnt_result`. Ten hours of "carried out" cells never left.
- Look at every side of the base before the hour the nests reach it: all raids came where no gun stood, first north (12h50), then the east mine, then north-west (18h20).
- A turret set without rounds is a turret lost: thirteen of nineteen fell while robots flew. `spine/lua/arm.lua` orders the rounds with the ghost.
- Everything backs up behind one plant: two dug-out coal drills starved the only plastic maker, its gas filled the tank, the tank stopped three refineries, and rocket fuel, lubricant
  and red circuits with them. `lua/fluids.lua` and `lua/need.lua` show such a chain in a minute.
- Robots are a belt with a limit: fifty carriers with orders for fifty thousand plates bring nobody anything. Rules of the workshop ask only when the store has plates to spare.
- `paste NAME @x,y` is refused where a tree stands; a paste of a file with `force` orders the tree out (`mini.fk` is such a file).
- Count what the kit gives and nothing makes: a hundred fuel cells are twenty-four hours of a small base, and the last one gives no warning.
- Coal needs no new road: a belt that stands full beside free ground feeds a power plant through four long hands (`plant.txt`, laid by `lua/ghost.lua`).
- A silo loads by itself only what the hub's list asks for; foreign goods in its rocket stop that until the rocket is sent off (`spider.lua launch`).
- A pod carries ten stacks. What is eleventh on the line stays aboard and nothing says so.
- On a new planet a spidertron with forty robots in its trunk is a base: it builds, mines rocks, carries to machines, all within 21 cells of where it stands. `carry` works out of its trunk.
  Every order has to be given with it in reach.
- Big volcanic rocks are the first tungsten: fifty rocks gave 280 ore. Calcite must be mined by a drill to count for its technology.
