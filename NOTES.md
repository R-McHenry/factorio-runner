# Run 18: tiny island

**The point.** One small island in an endless ocean: 19,400 tiles of land, no nests, no uranium, no oil but the kit's three wells. Iron 308k, copper 503k,
coal 285k, stone 129k, and then nothing. The island cannot pay for the whole tree, so the run spends it on getting off: rocket, platform, Vulcanus.

## The map
`python map/start.py FOLDER` makes it (seed 8, elevation_island, water scale 10; `map/map-gen.json`), with the library's own kit unchanged. Fluids: sea all round.
`map/survey.py` counted 12 seeds at four sizes; this is the smallest size at which all four ores still lie on land.

## How to rebuild
```
python map/start.py ../.game/main
python make_opening.py && python make_base.py && python make_north.py && python make_iron3.py && python make_rocket.py && python make_raft.py
./play.sh opening ; ./play.sh base ; ./play.sh north ; ./play.sh blue_run ; ./play.sh rocket ; ./play.sh raft
```
Each play ends in the save the next starts from (`opening`, `base_runs`, `blue_runs`, `silo_known`, `pack_made`). `run_rg.plan` was a rehearsal and is not needed.
`isle.py` holds what the scripts share, `jitter.py` finds places for loose machines that the router can serve, `showmap.py` draws a world, `lua/state.lua` and `lua/stuck.lua` tell how a game stands and what waits for what.

## Played (a game did this, from ghosts, on what the base held)
| stage | ends at | what stands |
|---|---|---|
| opening.plan | 0:23 | the kit's reactor (20 MW), burner pits, one hub, one lab; automation, electric drills, logistics known |
| base.plan | 1:31 | hubs 2 and 3; 14 iron, 10 copper, 6 coal drills; 22 + 12 furnaces; red and green science, 12 labs |
| north.plan | 2:35 | second iron line and steel, three wells and two refineries, plastic, sulfur, acid, lube; blue science (its last part was resumed from a checkpoint) |
| blue_run.plan | 5:36 | advanced oil at 2:57; blue about 15 a minute, all 12 labs busy; rocket-silo known |

## Only drawn
rocket.plan (robots' taps, wet hub 6, works hub 7, silo, landing pad, starter pack), raft.plan (the white-science station over Nauvis and the pad for its packs).

## Failed, and mended
- The first blue_run froze at 90 % of rocket-silo (7:20). The second iron mine lay on the thin south edge of the ore and was dug out by about 5:40; no iron for gears, no engines, no blue,
  and the red and green belts simply backed up. `make_iron3.py`: eight drills on the thick ore north of the first mine, fed into the old mine's belt.
  On a finite island count the ore under each drill before placing it (`resource` amounts, not tiles).

## Learned
- The kit has no furnaces: the hub's first job is six of them. Hub = one requester chest, four machines, two shared output chests (provider chests need blue science, the kit has ten).
- An arm that changes its recipe is taken down whole and built again; otherwise a hand can keep holding the old item.
- A burner drill on a patch's edge digs its four cells out in half an hour. Pits go on rich ground.
- The game runs about 150 times real time here, so waiting is cheap and a small factory is enough.
- 12 labs burn 14 silo packs a minute; past 15 packs a minute more science needs more labs, not more factories.
- Two consumers cannot share one belt lane pair in the router: iron and steel, plastic and sulfur need ports of their own.
- Take poles down only after their replacements stand: a pit's poles were also the south-west roboport's supply.
