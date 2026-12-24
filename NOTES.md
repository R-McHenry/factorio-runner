# Run 18: tiny island

**The point.** One small island in an endless ocean: 19,400 tiles of land, no nests, no uranium, no oil but the kit's three wells. Iron 308k, copper 503k,
coal 285k, stone 129k, and then nothing. The island cannot pay for the whole tree, so the run spends it on getting off: rocket, platform, Vulcanus.

## The map
`python map/start.py FOLDER` makes it (seed 8, elevation_island, water scale 10; `map/map-gen.json`), with the library's own kit unchanged. Fluids: sea all round.
`map/survey.py` counted 12 seeds at four sizes; this is the smallest size at which all four ores still lie on land.

## How to rebuild
```
python map/start.py ../.game/main
python make_opening.py && python make_base.py          # drawings into out/
./play.sh opening ; ./play.sh base                     # each play ends in the save the next starts from
```
`isle.py` holds what the scripts share, `jitter.py` finds places for loose machines that the router can serve.

## Played (a game did this, from ghosts, on what the base held)
| stage | ends at | what stands |
|---|---|---|
| opening.plan | 0:23 | the kit's reactor (20 MW), burner pits, one hub, one lab; automation, electric drills, logistics known |
| base.plan | 1:28 | hubs 2 and 3; 14 iron, 10 copper, 6 coal drills; 22 + 12 furnaces; red and green science, 12 labs |

## Learned
- The kit has no furnaces: the hub's first job is six of them. Hub = one requester chest, four machines, two shared output chests (provider chests need blue science, the kit has ten).
- An arm that changes its recipe is taken down whole and built again; otherwise a hand can keep holding the old item.
- A burner drill on a patch's edge digs its four cells out in half an hour. Pits go on rich ground.
- The game runs about 150 times real time here, so waiting is cheap and a small factory is enough.
