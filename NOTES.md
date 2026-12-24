# Run 18: tiny island

**The point.** One small island in an endless ocean: 19,400 tiles of land, no nests, no uranium, no oil but the kit's three wells. Iron 308k, copper 503k,
coal 285k, stone 129k, and then nothing. The island cannot pay for the whole tree, so the run spends it on getting off: rocket, platform, Vulcanus, whose lava is endless metal.

## The map
`python map/start.py FOLDER` makes it (seed 8, elevation_island, water scale 10; `map/map-gen.json`), with the library's own kit unchanged. Fluids: sea all round.
`map/survey.py` counted 12 seeds at four sizes; this is the smallest size at which all four ores still lie on land. `map/vulcanus.txt` is the ground of our Vulcanus round the camp (`~` lava, `^` cliff, `r` rock, `s` calcite).

## How to rebuild
```
python map/start.py ../.game/main
for m in opening base north iron3 rocket raft vulcan iron4 voyage town town growth; do python make_$m.py; done     # town twice: the first writes the bill the second's pad asks for
for p in opening base north blue_run rocket raft sails voyage camp town; do ./play.sh $p; done
```
Each play ends in the save the next starts from (`opening`, `base_runs`, `blue_runs`, `silo_known`, `pack_made`, `thrust_known`, `sails_up`, `landed`, `metal`, `town_stands`).
`FRESH=" " ./play.sh PLAN` goes on from the last checkpoint whose lines did not change. `run_rg.plan` was a rehearsal and is not needed.
`isle.py` holds what the scripts share, `jitter.py` finds places for loose machines that the router can serve, `showmap.py`, `shipmap.py` and `campmap.py` draw the island, the ship and Vulcanus.
Looking in: `python -m fk game --sim --folder .game/main --file challenge/lua/X.lua` from the toolkit's root, X = `now` (clock, ore, stock), `stuck`, `power`, `flows`, `wants`, `voyage` (the ship), `raft_guns`, `vulc`, `camp_state`.

## Played (a game did this, from ghosts, on what the base held)
| stage | ends at | what stands |
|---|---|---|
| opening.plan | 0:23 | the kit's reactor (20 MW), burner pits, one hub, one lab; automation, electric drills, logistics known |
| base.plan | 1:31 | hubs 2 and 3; 14 iron, 10 copper, 6 coal drills; 22 + 12 furnaces; red and green science, 12 labs |
| north.plan | 2:35 | second iron line and steel, three wells and two refineries, plastic, sulfur, acid, lube; blue science (its last part was resumed from a checkpoint) |
| blue_run.plan | 5:36 | advanced oil at 2:57; blue about 15 a minute, all 12 labs busy; rocket-silo known |
| rocket.plan | 8:01 | wet hub, works hub, processing units, the silo, landing pad and starter pack made |
| raft.plan | 10:53 | the raft over Nauvis, white science (about 5,000 packs), thruster known |
| sails.plan | 15:24 | engine, nine guns, more deck; Vulcanus discovered, logistic system known. About 60 technologies |
| voyage.plan | 17:35 | fourth iron cut; the raft loaded with a camp and the kit's spidertron, flown over with 2,000 rounds, **landed on Vulcanus** |
| camp.plan | (going) | the camp stands: well, 175 tiles of acid pipe, three steam turbines, two calcite drills, tungsten carbide, the **first two foundries made there**; the raft went home and arrived with about 100 rounds, nine guns |

The final files were edited after some of these plays; no fresh run of the whole chain has been made with them yet.

## Only drawn, or benched with free materials
- Benched (free): the hull, the ship there and back, the camp (17 MW, iron plates), the **town** (`town_bench.plan`: in 46 minutes 4,800 steel, 4,800 concrete, 4,800 iron plates, circuits, processing units, low-density structure and a loaded rocket).
- Drawn: `town.plan` (from `metal`): a wide rock tour for tungsten, the raft's second trip, the town built through a landing pad whose hand feeds a roboport.

## Next
Town up; third trip with electric engines, plastic and rocket fuel for a silo on Vulcanus; from there foundries and calcite home (50 ore + 1 calcite give about 112 plates, against 50), and metallurgic science.

## Failed, and mended
- The first blue_run froze at 90 % of rocket-silo (7:20). The second iron mine lay on the thin south edge of the ore and was dug out by about 5:40; no iron for gears, no engines, no blue,
  and the red and green belts simply backed up. `make_iron3.py`: eight drills on the thick ore north of the first mine, fed into the old mine's belt.
  On a finite island count the ore under each drill before placing it (`resource` amounts, not tiles).
- At 13:30 the reactor stopped for good: fifty spent cells lay in it. A hand and a chest take them out.
- By 16:00 every iron drill was dry with 38,000 ore left: both rows missed row y=37 by half a tile (`make_iron4.py`). The arm making space-platform foundation went on eating 34 steel a minute long after the last tile was laid, and all ore ran into steel until the belt was turned.
- The raft pressed no more rounds at 644: its hub was full, eight of 59 slots white packs. They came down, and furnaces took the white makers' places.
- The raft was lost once waiting over Vulcanus: 38 rounds a minute fired, 19 made. She drops her pods and leaves in the same two minutes. A leg costs about 1,000 rounds.
- The town's bench died twice of one loop: robots' charging pulled the grid down, so the calcite drills slowed, so the steam stopped. The well lives on panels of its own, and the town's grid is not joined to the camp's.
- What looked like a lava pool on my map was cliffs drawn with the same sign.

## Learned
- The kit has no furnaces: the hub's first job is six of them. Hub = one requester chest, four machines, two shared output chests (provider chests need blue science, the kit has ten).
- An arm that changes its recipe is taken down whole and built again; otherwise a hand can keep holding the old item.
- A burner drill on a patch's edge digs its four cells out in half an hour. Pits go on rich ground.
- The game runs about 150 times real time here, so waiting is cheap and a small factory is enough.
- 12 labs burn 14 silo packs a minute; past 15 packs a minute more science needs more labs, not more factories.
- Two consumers cannot share one belt lane pair in the router: iron and steel, plastic and sulfur need ports of their own.
- Take poles down only after their replacements stand: a pit's poles were also the south-west roboport's supply.
- A cargo pod holds ten stacks. What does not fit stays aboard and nothing says so.
- A spider's robots do not put robots into a roboport; a hand from a chest or a landing pad does.
- 57 volcanic rocks gave about 340 tungsten ore: three foundries' worth.
- A pipe beside a pipe of another fluid joins it: the router does not see what was laid by hand, so those cells are kept off.
