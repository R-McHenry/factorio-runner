# Run 15: recursive blueprints

**The point.** Factories that build themselves: a blueprint that carries what lays it. One main run from the standard kit,
and free benches that each take one idea further.

## What stands

### In the main run (real: standard map and kit, nothing created by script)

`tools/run.py`. The player lays ghosts, carries fuel and picks research for 28 minutes, builds the **meristem** (one deployer,
a few combinators, a scanner) and puts one blueprint book into it, 19 thousand characters long. After that the player only picks research.
The base then laid itself, in run `m3` (`out/m3.log`, `out/m3.svg`):

| game minute | the meristem laid |
|---|---|
| 29 to 36 | iron, circuits, gears, furnaces; the brains of mines and smelters |
| 45 to 49 | packs, labs' brains, two roboports, a second coal row |
| 90 to 98 | a second iron mine and smelter (after a wait for poles), steel |
| 98 to 104 | pumpjacks, bricks, refinery, chemical plants |
| 128 to 145 | plastic, red circuits, engines, blue packs |
| about 300 | `construction-robotics` known, on packs it made itself |
| 300 to 410 | makes roboports; the territory spreads by itself from 6 to 32 of them |

At minute 410: 47 technologies, 4379 red and 3921 green packs, 83 drills, 32 furnaces, 44 assemblers, 24 labs, 165 deployers.
Not done there: no turrets, though the territory comes near nests (none has attacked). No science beyond blue.
Run `m4` is the same tape with shorter waits (resumed once from its own save): blue packs laid at minute 137, 59 technologies and 21 roboports at 420 (`out/m4.svg`).

### On free benches (things, research or a map given by script)

| script | idea | what the game did |
|---|---|---|
| `lattice.py` | a roboport cell that copies itself to every free, dry side | 1 to 77 ports in 14 min; goes round lakes |
| `flood.py` | a mining tile that copies itself wherever there is ore | 4 to 46 drills in 2 min, in the shape of the patch |
| `prospect.py` | both: a territory that finds ore and plants mines | 95 ports, mines on iron, copper and coal in 7 min |
| `carpet.py` | **no mod at all**: ghosts laid once, each roboport behind a power switch that closes when the stock can pay | one cell for each delivery, 6 of 6 |
| `replicator.py` | a cell that makes a cell: mines, smelts, assembles and lays its own copy | second cell after 14 min; first design 34 cells at 150 min; with its own robots in every cell 36 at 84 to 90 min, all the ground there was (`out/replicator.svg`) |
| `tissue.py` | on the real map, one genome, cells that become what the stock is short of | mines, iron, copper, steel furnaces and malls by need; slow after an hour, copper is short |
| `upgrade.py` | the second generation: a page laid *over* a cell with steel furnaces, red belts, fast arms, that then lays itself on the next cell | six smelter cells rebuilt in 45 s from one page on the first |
| `platform.py` | a space platform whose raft copies itself to every side, out of the hub's stock, no robots | 1 to 45 rafts in 6 min, every one paid for |
| `sierpinski.py` | a rule in place of a plan: lay a child only if its other parent is missing (rule 90) | Sierpinski's triangle, 32 rows, 243 rafts, exact (`out/sierpinski.svg`) |
| `t_robots.py` | the robot works on a save of the main run, given ready built | batteries, lubricant and 4 electric engines a minute |
| `guard.py` | two turret posts that watch and rebuild each other, brain and genome too | a post destroyed whole is back in 30 s; 120 medium biters left no loss |

`replicator.py` is given roboports, requester and provider chests, robots, electricity, and a made world with the same ore under each site.

## The rules of this run

Vanilla 2.1.28 has nothing that lays a blueprint without a player. So the run uses its own small local mod,
`mod/recursive-seed` (written here, no code from others): `blueprint-deployer`, `area-scanner`, and the technology
`recursive-blueprints` (50 red packs), which also gives the combinators. Both things cost circuits and are made in the mall.
Everything else is the game, Space Age on. `carpet.py` shows how far vanilla goes: paced growth, but of a fixed length and blind to the ground.

- A deployer lays page `signal-P` of its book at `X,Y` when `construction-robot` is on. `deconstruction-planner` orders out a box.
- A blueprint cannot hold itself. An empty deployer with `signal-C` copies the book from another one on the same circuit wire,
  so the red wire, pole to pole, hands the genome down.
- A scanner counts ore, ghosts, water, nests and own things in a box, and can probe one tile.
- `signal-S` makes a deployer shy: it waits after any other one on its wire has laid something.

## How the main run works

1. **Cells** (`organs.py`, pages 1 to 9). The tip of an organ lays the next cell when *what it eats piles up, what it makes does not,
   the cell itself is finished, that has lasted 30 s, and the organ is not yet at its length*.
2. **The tape** (`program.py`, pages from 10): one organ a page. Every page also redraws the mall, so that it makes the bill of the *next*
   page, and the meristem's own brain, so that it waits for that bill. The program rewrites its reader.
3. **The knife**: a second deployer orders out what has done its work, for the kit's 10 requester and 10 storage chests must be used again.

## Lessons

Growth
- *Pay first.* Wait until the stock holds the whole bill. Ghosts laid ahead of the stock starve each other.
- *Finish before dividing, and wait.* Without that a smelter ran to 113 furnaces; with it 25 did the same work.
- *A jam at the home end reaches the tip too late.* Smelters outran it, so organs got a fixed length: a probe on the tile where the first cell stands.
- *Mine only what is short.* The first tissue spent all its drills on coal and stone and starved for iron.
- *Growth moves the bottleneck to carrying.* 26 replicator cells shared 200 robots and none was ever free. Each cell must bring its own
  carriers, and heavy goods must go by hand: drill to furnace, cable to circuits.
- *What reaches the stock can be a wrong picture.* Brains that all see one full stock all spend it: a lock (ghosts anywhere) or shyness.

Order
- *The mall must know the first bill, and the last.* The meristem waited for 8 drills while the mall stopped at 4. After the last page the
  territory needed 13 poles and the mall stopped at 12: the tape now ends with a standing order.
- *Look at unlocks.* Chemical plants come only once a pumpjack has drawn crude, so wells and works are two pages.
- *A bench cannot make what its own page needs.* Move the trade one page earlier.

Benches (assemblers whose recipe changes)
- An inserter that holds the old thing never lets go: the page before stops the bench.
- Leftovers fill the output chest, and then no new recipe is taken. Robots empty storage chests before provider chests, so the makers
  of gears and circuits must be limited by the whole stock.

Traps
- Circuit wires longer than the reach are left out of a blueprint without a word: check lengths when drawing.
- Robots ordered into a roboport need a slot of their own: the first slots are taken by robots that come home. The last one works.
- An order to take down a 1 by 1 box also takes what touches its edge.
- Scarce kit things rule the order: poles until `electric-energy-distribution-1`, chests until `construction-robotics`.

## Rebuild

`python` 3.12 in the toolkit folder, `cd challenge/tools`:

    ./bg.sh m4 420                      # the main run from the kit; lines in /tmp/m4.log, a row a minute in out/m4.jsonl
    ./bg.sh m4 420 resume p24 25        # from the save at page 24, page 25 next
    python program.py                   # the pages, their bills
    python map.py m4 -60 -30 120 95     # what stands, as text;  python ports.py m4   the territory, coarse
    python chart.py m4                  # out/m4.svg
    ./job.sh rep replicator.py 120      # a bench in the background, lines in /tmp/rep.log

`mod/` is packed by `g.py`; `designs/plant.fk` + `tools/make_plant.py` give the reactor (`out/plant.fkp`).

## Ideas not built

- The whole base as a page of its own book: a daughter base where the scanners find four ores. `tissue.py` is the step before it.
- Guard posts as a page of the territory, planted where a scanner sees a nest.
- A tape written by the base: combinators that choose the order of the pages by what is short, as the tissue does with its plots.
- Upgrades as pages: the same cell drawn with better machines over the old one.
