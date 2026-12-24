# Run 15: recursive blueprints

**The point.** A base that builds itself. One blueprint book, put by hand into one chest, holds every organ of the base and
the order in which they come. Circuits decide when each is laid. Robots build it from what the base has made.

## What stands (what a game really did)

*Zygote runs, from the standard kit (`tools/run.py`).* The player plays the first 26 minutes as ghosts and carries, researches
`recursive-blueprints`, builds the **meristem** (one deployer, two combinators, one scanner) and puts the book into it at
minute 28. After that the player only chooses research. See **Runs** below for how far each one came.

*The older way (`program.ON = False`)*: the player lays each organ's root by hand, and only the tips copy themselves.
At 130 minutes: 49 drills, 25 furnaces, 54 assemblers, 24 labs, 30 technologies, 2088 red and 1447 green packs.

## The rules of this run

Vanilla 2.1.28 has nothing that lays a blueprint without a player. So the run uses its own small local mod,
`mod/recursive-seed` (written here, no code from others): `blueprint-deployer`, `area-scanner`, and the technology
`recursive-blueprints` (50 red packs), which also gives the combinators. Both cost circuits and are made in the mall.
Everything else is the game: Space Age on, standard map and kit, nothing created by script in the run.
Benches `t1`..`t5` are free (things and research given by script) and say so.

- A deployer lays page `signal-P` of its book at `X,Y` when `construction-robot` is on. A `deconstruction-planner` signal orders out a box.
- A blueprint cannot hold itself. An empty deployer with `signal-C` copies the book from another one on the same circuit wire.
  So the red wire, pole to pole, is how a cell hands its genome to its child.
- A scanner counts ore, ghosts, water, nests and own things in a box.

## How it works

1. **Cells** (`tools/organs.py`, pages 1 to 8): drill rows, smelter columns, packs, labs, steel. The tip of an organ lays the next
   cell when *what it eats piles up, what it makes does not, the cell itself is finished, and that has lasted 30 s*.
2. **The tape** (`tools/program.py`, pages from 9): one organ a page. Every page also redraws
   - the mall, so that it makes the bill of the *next* page, and
   - the meristem's own brain: the constant now names the next page, the decider asks for the next page's bill.

   So the program rewrites its reader, and nothing is laid before the stock can pay for it.
3. **The knife**: a second deployer beside the meristem orders out what has done its work (the kit has only 10 requester
   and 10 storage chests, and more come only after blue science).

## Lessons

- *Pay first.* Ghosts laid ahead of the stock starve each other. A page that waits for its bill needs no other clock.
- *The mall must be told the first bill too.* The meristem waited for 8 drills while the mall stopped at 4.
- *Count its own organs.* The meristem's knife needed one more constant combinator than the mall was told to make: a deadlock.
- *Rest a bench before its trade changes.* An inserter that holds a copper plate when the recipe turns to labs never lets go.
  The page before now stops that bench.
- *Finish before dividing.* Without the ghost count and the patience, a smelter overran to 113 furnaces; with them 25 did the same work.
- *Scarce kit things are the real limit*: poles until `electric-energy-distribution-1`, storage chests until `construction-robotics`.
- Growth stops where the robots' reach stops: packs cells beyond x=120 stay ghosts.

## Rebuild

`python` 3.12 in the toolkit folder, `cd challenge/tools`:

    ./bg.sh m1 240                 # from the kit; lines in /tmp/m1.log, a row a minute in out/m1.jsonl
    ./bg.sh m1 240 from opening    # again from the save at minute 26
    python program.py              # the pages, their bills
    python map.py m1 -60 -30 120 95    # what stands, as text

`mod/` is packed by `g.py`; `designs/plant.fk` + `tools/make_plant.py` give the reactor (`out/plant.fkp`).
