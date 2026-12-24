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
