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

## What is only drawn (not yet built in the game)
- grow4: iron and copper mines at full belt width, second smelters, steel, the mall's east half. grow5: red and green science, 32 labs, circuits.
- grow6: `make_oil.py` (six wells, 350 tiles of pipe with one pump, three refineries, chemistry), `make_blue.py` (blue science).
- `make_silo.py`: processing units, low-density structure, bricks, concrete, the silo.

## What went wrong and what it cost
- Chests that take ore from a line filled up (2,400 pieces each). Ordering one out sent all forty robots carrying ore two at a time for half an hour, and nothing was built.
  `lua/bar.lua` sets a bar on such chests from the start; do not order out a full chest.
- A logistic chest is the scarce thing until advanced circuits: 10 requesters, 10 passive, 10 storage, 1 active. A ghost that waits for one stops a plan at `ghosts <= 0`.
- `research A B` adds to the queue; it does not move A before what is running. `lua/research.lua` sets the queue anew.
- A pole pasted without a wire to the net stays dark: `wire_poles` now refuses an empty list of poles to join.
