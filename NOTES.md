# Run 15: recursive blueprints

**The point.** Factories that build themselves: a blueprint that carries what lays it. One main run from the standard kit,
and free benches that each take one idea further.

**In short.** One book of 41 thousand characters, put into one chest at minute 28, built the base from red packs to robots and 46 to 50 roboports by minute 455 to 500, and
44 to 64 techs (most: `m11`, with one chest opened by hand). `m8` and `m15` fell to biters, others stopped at a jam that a later tape mends. The last, `m16` (taken up from `m15`'s save at 212), beat off the attack that ended `m15`
and was still growing at minute 476, when the job ended.
On benches: sixteen designs that copy, heal, upgrade, move or stop themselves; the best to look at first are `outpost.py`, `tissue.py` on four maps, `nomad.py` and `sierpinski.py`.

## What stands

### In the main run (real: standard map and kit, nothing created by script)

`tools/run.py`. The player lays ghosts, carries fuel and picks research for 28 minutes, builds the **meristem** (one deployer,
a few combinators, a scanner) and puts one blueprint book into it, 40 thousand characters long. After that the player only picks research.

| game minute | the meristem lays | run |
|---|---|---|
| 29 to 36 | iron, circuits, gears, furnaces; the brains of mines and smelters | m6, m7 |
| 45 to 98 | packs, labs' brains, roboports, more coal and iron, steel, pumpjacks, refinery | m6, m7 |
| 118 to 122 | red circuits, engines; assemblers 2 run through the pack organ by themselves | m6, m7 |
| 134 | blue packs | m6, m7 |
| 163 | benches and circuit makers get assemblers 2 | m6, m7 |
| 213 | `construction-robotics` known; the base makes its first roboport | m6, m7 |
| 222 | the robot works: heavy oil, lubricant, acid, batteries, electric engines | m6, m7 |
| from 230 | the lap: chests, turrets, poles, roboports, frames, robots, round and round | m6, m7 |
| 375 / 442 | 15 / 25 roboports, 130 / 150 logistic robots, of which the kit gave 50 and the base made the rest (`out/map_m7.svg`) | m7 |

`m6` and `m7` were played from the kit to minute 125 or so and then resumed from their own saves whenever the tape was mended, so no one of them
is a run in one piece with the last tape. **`m8` to `m15` are** (`m16` is not): next heading.
Earlier runs, kept for their curves: `m3` (one piece, first tape: blue packs 145, `construction-robotics` 300, 32 roboports at 410), `m4`.

By minute 440 `m7` stood still at the iron: 23 of 83 drills on dug-out ground. The page "iron C" answers that in `m8`.

### In one piece from the kit

- `m8` (555 minutes, `out/m8.log`): `construction-robotics` 193, the lap from 215, 15 ports at 325, 25 at 430, 34 at 550 with the first four guns, 60 techs,
  5450 red and 5080 green packs. Then it died of two things at once. At minute 515 some thirty small biters came over the water from the north-west and
  ate the oil works, the roboport beside them and every pole there: the base had guns only at the edge of the territory. And the lap was waiting for eight
  roboports, which need red circuits, which need the oil, which needed poles, which the lap would only have made some pages later.
- What a lap costs, measured there: 67 minutes for eight roboports (one red-circuit stock of 100, 360 needed) and 27 for fifty robot frames.
- `m9` (535 minutes, `out/m9.log`): red circuits stocked to 400, assemblers 2 on the lap bench, builders as well as carriers: 15 ports at 300 instead of 325, 25 at 365
  instead of 430. It stood still from 460: two pages of the lap had been laid within a second and the bench kept its rest order, so no more robots were made.
- `m10` (`out/m10.log`): a home guard (four posts of four turrets, a page of the lap, so that each round draws again what biters took), robot frames also on the
  bench of the blue packs once the first lap is round (growth before science), a roboport page that ends when red circuits run dry. 20 ports at 320, 25 at 392.
  Then I looked at what it starved for: copper cable, all of it through one slow hand of 50 a minute. Two fast hands ordered by me at minute 380 (not by the genome) gave
  34 ports at 410. Research stood still from 270, on a technology that wants the blue packs it had given up.
- `m11` (`out/m11.log`): the two fast hands are in the genome; the copper smelter grows (its probe for "I am long enough" had always looked at the kit's solar panels);
  research skips what needs blue packs when none are made. 20 ports at 335, 30 at 375, 32 at 400: the fastest of all. Then it stood still with every stock full: the
  chest of the lap's bench has eight open slots, and leftovers of six other goods lay in them. No room for a roboport.
  I opened that chest by hand at 455: 41 ports at 464, 50 at 500, 64 techs at 515 (`out/map_m11.svg`).
- `m12` (`out/m12.log`): twenty slots there. 29 ports at 370, 32 at 395, 41 at 455 with 46 techs and nothing touched by hand. By then 523 small biters had come and died before
  the home guard and nothing of the home was lost, but two of the four posts had fired their last round, and no magazines were being made: the bench that also makes drills and
  deployers had stopped. Each time the wires change its recipe it throws what it holds into its own output chest: 1801 iron plates, all its slots. Robots never fetched
  them, for the belt kept the storage chests full.
- `m13` was stopped early for a wrong number in the steel smelter's probe.
- `m14` (`out/m14.log`): steel smelter with a second cell. 33 roboports at 385, 40 at 430, 47 at 480, 56 techs. From about 455 its automatic bench stood still as in `m12`.
- `m15` (`out/m15.log`): plates and cable go from the belt into the stock only while the whole stock is low, so what lies elsewhere is used first;
  magazines are a page of the lap, and the guard page after it brings every standing turret ten more (tried on a bench: laying a turret with ammunition over one that stands
  orders the ammunition). 35 roboports at 390, 46 at 455, 205 carriers and 105 builders, 44 techs, 3822 red and 3559 green packs. The bench no longer stops, the home turrets had
  50 magazines each at 415, and five posts stood by the nearest ports towards the nests, laid by the cells themselves. **Then it was overrun from the west.** From about 450
  small biters came in numbers (159 killed by 435, 513 by 457, 621 by 478) at one post of four turrets; its magazines ran out, and they ate the western copper row, half the iron
  rows, a roboport and the labs. At 478, where the run ended with the job: 46 roboports, 47 of 99 drills, 31 furnaces, 1 lab, 996 ghosts, no plates in stock. It would not have come back by itself.

- `m16` (`out/m16.log`), **the tape in this folder now**: `m15` taken up again from its own save at page 42 (minute 212), so not in one piece. Seven posts round the home in place of
  four, three of them in the west; more magazines a lap (320); turret damage and shooting speed right after `logistic-robotics`. At 476,
  where the job ended with the game still going: 46 roboports, 45 techs, 3911 red and 3462 green packs, all 99 drills and 24 labs standing. The attacks that ended `m15` came
  from minute 450: 282 small biters killed, 119 by the west and 122 by the oil posts. Lost in all: one roboport, one pole, three robots. The home turrets
  held more magazines after them than before (`out/map_m16.svg`). What later hours bring was not seen.

- `m17` (`out/m17.log`): the tape in this folder from the kit, cut off by the end of the job: page 27 laid at minute 128, nothing amiss up to there. Everything after that page is
  seen only in `m16`. `run.py` now saves every game hour (`h1`, `h2`, ...); `m16` had no save after page 42, so it could not be taken further. `resume` was written for saves
  along the tape: from an `h` save in the lap it must first be taught where the lap stands.

### On free benches (things, research or a map given by script)

| script | idea | what the game did |
|---|---|---|
| `lattice.py` | a roboport cell that copies itself to every free, dry side | 1 to 77 ports in 14 min; goes round lakes |
| `flood.py` | a mining tile that copies itself wherever there is ore | 4 to 46 drills in 2 min, in the shape of the patch |
| `prospect.py` | both: a territory that finds ore and plants mines | 95 ports, mines on iron, copper and coal in 7 min |
| `carpet.py` | **no mod at all**: ghosts laid once, each roboport behind a power switch that closes when the stock can pay | one cell for each delivery, 6 of 6 |
| `replicator.py` | a cell that makes a cell: mines, smelts, assembles and lays its own copy | second cell after 14 min; first design 34 cells at 150 min; with its own robots in every cell 36 at 84 to 90 min, all the ground there was (`out/replicator.svg`) |
| `tissue.py` | on the real map, one genome, cells that become what the stock is short of | 58 cells after 90 min: 80 drills on three ores, 114 furnaces, 6 malls, each where it was needed; when the stocks were full only the territory grew on (`out/map_tis58.svg`). With a sixth kind of plot, twelve laboratories with their own pack makers, laid when plates, circuits and cable are plentiful: first labs at minute 60, at 102 five such plots, 2277 red and 2022 green packs, 10 techs (its bench knows all techs but a list left open for it), 52 cells (`out/map_tis.svg`) |
| `solar.py` | power that follows the need: a territory cell full of panels and accumulators that copies itself only while its own batteries stand under 30 % | load raised by hand from 1.9 to 9.6 to 28.8 MW: it stood still when there was enough, and answered each rise within 2 to 4 minutes, 1 to 4 to 9 cells. For one or two minutes after each rise the load was starved (a fifth of its power). It grows too far, 51 MW for 28.8; with less patient sides 75 (`out/solar.svg`) |
| `nomad.py` | a mine that moves: the ore tile has a fifth brain that looks at its own ground, and when the ore is gone it orders the tile taken down, all but the pole; the parts pay for the next tile | thin ore, parts for 2 more tiles: 24.4 thousand ore dug against 8.6 thousand when the tiles stay; with parts for 8: 32.7 against 23.7, after which every tile had taken itself away (`out/nomad.svg`) |
| `seeker.py` | a belt that finds its own way east: each piece has two eyes, turns its last tile and lays the next piece where it is free, hand on the wall round water and buildings; then it sleeps for ever, only the tip thinks. Four pages, 1905 characters | from (-110,-48) south round the lake, 210 tiles, in about 4 min, and plates put on at the start arrived at the tip (`out/map_seek.svg`); from (-110,-80) the same book went north round it (`out/map_seek2.svg`). Script-laid roboports with parts stood along the way |
| `outpost.py` | the seeker with its belts turned home: when the ground ahead holds rich ore the tip plants six drills and the road ends there. Eight pages, 2989 characters | 28 pieces out, a mine on stone 200 tiles away, and the ore rode home round the lake into the chest at the start until it was full, 2400 pieces by minute 16 (`out/map_outp.svg`). Script-laid roboports with parts stood along the way here too |
| `tissue.py MIN SEED` | the same tissue genome on other maps, started where one of its own eyes sees iron | seeds 3, 7 and 11 beside the standard map: 44 to 73 cells and 490 to 760 machines after 100 min, with labs and the ten technologies on all four (`out/worlds.svg`). Two seeds stood still at first: see the lessons on ghosts and on the start |
| `upgrade.py` | the second generation: a page laid *over* a cell with steel furnaces, red belts, fast arms, that then lays itself on the next cell | six smelter cells rebuilt in 45 s from one page on the first |
| `regrow.py` | a block of nine territory cells destroyed whole, no ghosts left | the neighbours lay them again: 9 of 9 back after 7.5 min, while the edge went on growing |
| `platform_raft.py` | a space platform whose raft copies itself to every side, out of the hub's stock, no robots | 1 to 45 rafts in 6 min, every one paid for |
| `rivals.py` | selection: a greedy and a careful raft on one platform with one stock for 44 | greedy 37 and 19 more it could not finish, careful 1: greed takes the ground and leaves ruins. Alone the careful kind paid for all of its 45 |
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
4. **The second generation** (`organs.second`): the page "packs II" is laid over the first pack cell (signal-U: over what stands, better
   machines become upgrade orders). Its brain says *if a cell stands behind me, lay my page on it*, so assemblers 2 run through the organ.
5. **The lap** (`program.LAP`): when the tape has run out the meristem goes round. One bench makes chests, turrets, roboports, frames and robots
   in turn, each page waiting for the last one's goods, and stands still until something runs short. One page of it draws the home guard again.
6. **The territory** (`territory.py`): a roboport cell with nine brains: four for its neighbours, four that plant a mine where they see ore,
   one that puts up four turrets where a nest is near. Each new cell brings five carriers and two builders.

## Lessons

Growth
- *Pay first.* Wait until the stock holds the whole bill. Ghosts laid ahead of the stock starve each other.
- *Finish before dividing, and wait.* Without that a smelter ran to 113 furnaces; with it 25 did the same work.
- *A jam at the home end reaches the tip too late.* Smelters outran it, so organs got a fixed length: a probe on the tile where the first cell stands.
- *Mine only what is short.* The first tissue spent all its drills on coal and stone and starved for iron.
- *Growth moves the bottleneck to carrying.* 26 replicator cells shared 200 robots and none was ever free. Each cell must bring its own
  carriers, and heavy goods must go by hand: drill to furnace, cable to circuits.
- *Care only pays among the careful.* One hasty kind on the same stock and the patient ones never get to lay (`rivals.py`): the rule of patience must be in the genome of all.
- *What reaches the stock can be a wrong picture.* Brains that all see one full stock all spend it: a lock (ghosts anywhere) or shyness.

- *A cell must draw the bond to its neighbours from its own side.* The regrown cells first came up without genome and power, because the last pole
  of the neighbour's arm had died too, and nobody drew that wire again.
- *A child keeps the genome it was born with.* After a change of the book the old cells go on laying old pages, by number.
- *An eye that has not looked yet says "nothing there".* A newborn must see itself before it may count.
- *Things that pass are not things that stand.* The scanner first counted robots overhead, so busy ground never looked free.
- *Research is growth too.* Fifty robots carried the whole base; a first list of techs asked for a blue pack before there was one and froze everything.

What stops growth, in the order it was met

| system | stopped by | then |
|---|---|---|
| lattice, flood | the stock, then construction robots | grows along its edge only |
| replicator | logistic robots, all in the air | each cell brings 50: twice as fast |
| main lap | pages laid 15 ticks apart when their goals were met already: the counter runs on over the change of pages; a bench kept the order of its rest page and `m9` stood still at 460 | the deployer itself keeps the patience from the last page it laid |
| copper and steel smelters | never grew past six furnaces, in every run: the probe tile that says "long enough" lay under a solar panel of the kit, and on a belt of the home | the probe looks further; one to remember, a brain that sees *something* does not know what |
| tissue | other worlds: a few ghosts that cannot be paid for kept the signal "somebody builds" up for ever; mining tiles spent the same four drills several times | up only from a dozen ghosts; tiles are shy too |
| tissue | circuits held by too many malls; robots; cable; stone | malls only when circuits are short |
| main run | poles, then packs, then the kit's 50 robots | robot works |
| main run, at 380 | copper cable, all of it through one slow arm; then circuits, for want of copper | two fast arms: 25 to 34 roboports in 18 minutes |
| main run, at 400 | nothing at all, every stock full: the lap bench's output chest had no slot left for a new kind of thing | twenty slots in place of eight |
| main run, at 460 | the automatic bench's own output chest, filled by leftovers of its recipe changes | the belts fill the stock only while it is low |
| main run, at 420 | steel, for want of iron plates: 17 iron furnaces, all of them busy | next: more iron smelters |
| main run, at 450 | biters: the wider the territory, the more nests it wakes, and all the attacks fall on the first post in their way | three posts there, more magazines, turret research earlier: held (`m16`) |
| main run, later | red circuits; then the first iron row was dug out | two benches for red circuits; a third row |

Order
- *The mall must know the first bill, and the last.* The meristem waited for 8 drills while the mall stopped at 4. After the last page the
  territory needed 13 poles and the mall stopped at 12: the tape now ends with a standing order.
- *Look at unlocks.* Chemical plants come only once a pumpjack has drawn crude, so wells and works are two pages.
- *A bench cannot make what its own page needs.* Move the trade one page earlier.
- *Waiting for a number can be a trap.* The lap waited for 18 robots while the territory took ten from under it and the frames were gone. Such a page
  also goes on when its raw material is spent.
- *A page that waits must not already have stopped the bench it waits for.*

Benches (assemblers whose recipe changes)
- An inserter that holds the old thing never lets go. Stopping the bench a page earlier mostly helps; what always helps is the knife: it orders
  out the hands of the bench (signal-I), and the next page lays new ones.
- Leftovers fill the output chest, and then no new recipe is taken. Robots empty storage chests before provider chests, so the makers
  of gears and circuits must be limited by the whole stock.

Traps
- Circuit wires longer than the reach are left out of a blueprint without a word: check lengths when drawing.
- Robots ordered into a roboport need a slot of their own: the first slots are taken by robots that come home. The last one works.
- An order to take down a 1 by 1 box also takes what touches its edge.
- Scarce kit things rule the order: poles until `electric-energy-distribution-1`, chests until `construction-robotics`.

## Rebuild

`python` 3.12 in the toolkit folder, `cd challenge/tools`:

    ./bg.sh m18 1500                    # the last tape
    ./bg.sh m8 900                      # the main run from the kit; lines in /tmp/m8.log, a row a minute in out/m8.jsonl
    ./bg.sh m8 900 resume p24 25        # from the save at page 24, page 25 next
    python program.py                   # the pages, their bills
    python map.py m8 -60 -30 120 95     # what stands, as text;  python ports.py m8   the territory, coarse
    python draw.py m8 "title"           # what stands, drawn: out/map_m8.svg
    python chart.py m8                  # out/m8.svg;  chart_runs.py  all one-piece runs;  chart_{rep,sol,nomad,worlds}.py  the benches
    ./job.sh rep replicator.py 120      # a bench in the background, lines in /tmp/rep.log

`mod/` is packed by `g.py`; `designs/plant.fk` + `tools/make_plant.py` give the reactor (`out/plant.fkp`).

## What comes next for the main run

1. A guard that grows with the attacks. Four turrets on each side were too few at 450 (`m15`); seven posts held at 476 (`m16`), but their number is fixed. The brain exists: `guard.py` counts its own cartridges, and `solar.py`
   shows how a cell copies itself while something runs low. A post that lays another post beside it whenever its cartridges fell would be both.
2. `m16`'s tape in one piece from the kit (`m17` began it): `./bg.sh m18 1500`.
3. More iron furnaces (301 plates a minute feed everything), then circuits.
4. Not seen yet in the main run: a mine planted by the territory. The first far iron came under a port's eyes in `m11` and `m15`, when the stock had no poles or deployers left.

## Ideas not built

- The whole base as a page of its own book: a daughter base where the scanners find four ores. `tissue.py` is the step before it.
- A tape written by the base: combinators that choose the order of the pages by what is short, as the tissue does with its plots.
- A platform that eats asteroids to grow: one raft of 64 foundation takes some 6400 ore, 300 chunks and more. Far too slow with a few collectors.
- `outpost.py` in the main run: a road out for every ore that runs short, in place of robots that carry ore over a kilometre.
- The tissue with its own light: `solar.py` as a seventh plot, laid when the batteries run low; its bench draws from a free source so far.
- Every mining tile a `nomad`: in the main run a quarter of the drills stood on dug-out ground by minute 440, and nobody took them away.
- Heredity with change: a page is copied exactly. If the deployer filled in a parametrised blueprint from its wires, a child could be a little different from
  its parent (a longer wait, another ore), and the rivals of `rivals.py` could be left to find the good number themselves.
