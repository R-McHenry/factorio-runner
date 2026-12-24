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

## What is only drawn or under way
- grow6 (running): six wells, 350 tiles of pipe with one pump, three refineries, chemistry (`make_oil.py`), blue science (`make_blue.py`).
- grow7: processing units, low-density structure, concrete (`make_silo.py`); second iron and copper lines with four smelters (`make_second.py`).
- grow8: the silo. grow9: the first platform (`make_station.py`).

## How to look
- `python look.py grow6 1`: the last look a play recorded, and what it did. `now.sh` loads the newest state into a second game, `lk.sh lua/idle.lua` asks it why machines stand.

## What went wrong and what it cost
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
