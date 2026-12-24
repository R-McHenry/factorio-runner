# Run 04: no logistic bots

**The point:** nothing in the base moves by logistic robot, not even at the start. Belts carry; construction robots build, and
where something is needed once (a reactor's cells, a workshop's ingredients) they carry it as an *item request* (what a player does by
clicking items into a machine from the map). No requester chest is ever placed: the kit's ten lie in the store. The kit's 50 logistic
robots sit in the first roboport and have never had an order.

Standard map and kit (seed of the toolkit's kickoff, 2.1.28, Space Age, biters on). Everything is ghosts, deconstruction orders, item requests,
recipes and research. No item is made by script. No bench game has given the run anything: `.game/bench` was used to read the ground and, with free items, to try out the space station (`ship.py`) before it is built for real.

## How it is built
- `fac.py`: a drawing library of its own (tiles, a belt router and a pipe router by A*, greedy poles). Pure drawing.
- `base.py`: the base, one function a stage, always drawn in the same order, so a stage can be routed round what stands.
- `game.py`: the game by RCON: ghosts, orders, requests, stock, flow. Time only moves when a script asks for it.
- `bench.py`: the workshop (assemblers fed by item requests), `raise_stage` (make what is missing, order, wait), `Study` (research list).
- `boot*.py`: the play itself, in order: `boot boot1 boot2 boot3 boot4 ...`; each loads nothing and saves a state (`b1`..).
- Rebuild: `python -m fk sim start --kickoff --folder .game/main`, then the boot scripts in order. About four minutes of real time to blue science.
- `data/`: the ground (from a survey), recipes, technologies, sizes, read from the game.

## What stands (played, in the real run)
| game time | what |
|---|---|
| 0:06 | reactor warm, 100 cells carried once into an iron chest, fuelled by a hand under 650 degrees |
| 0:20 | automation, from burner pits and a workshop of three assemblers |
| 0:33 | first belt-fed iron row, then copper |
| 2:53 | red and green science by belt, 20 labs. (Two hours of it went on waits that could never come true, replayed since.) |
| 3:26 | second iron row, 23 plates a second in all |
| 3:40 | steel, bricks |
| 3:54 | oil |
| 4:21 | blue science, 26 a minute |
| 5:25 | ring of 25 stands of four gun turrets (a first go without it lost the reactor and five ports at 4:46; reloaded from 4:21) |
| 6:33 | new roboports from red circuits: iron rows, south, south-east, rocket works |
| 7:58 | rocket silo researched |
| 8:06 | advanced oil, cracking, lubricant, solid and rocket fuel; the wet workshop (concrete, electric engines) |
| 8:24 | rocket works in the east: 4 machines of low density structure, 3 of processing units, acid |
| 10:05 | western stands, batteries |
| 10:52 | 160 military packs from the workshop |
| 11:29 | first blocks of guns at the nests by the north-east iron (one spawner of seven dead) |

## What went wrong, and what it was
- The spider's robots take things apart too and keep what they take: its trunk is a network of its own. The stock is read from the roboports' network only.
- Refineries cannot be made before a pumpjack has pumped (a trigger technology); the workshop now asks which recipes are known.
- A splitter cannot be ordered over a belt: the belt goes first, then the splitter.
- Provider chests need red circuits. Until then plain iron chests, which robots empty on request (`PULL`).
- Two roboports 52 apart are two networks. New ports need blue science, so the port at the iron rows moved east.
- A study without its packs at the head of the queue stops every lab: `Study` only takes what the packs in hand allow.
- **Magazines ran out at about 9:20** and 37 turrets stood empty: 120 turrets and part of the works were lost. Three benches now do nothing but rounds, gears and spare
  turrets (`Watch` in `bench.py`), and every minute of the game each turret under six rounds gets ten.
- Red circuits drained into a chest and blue science starved for an hour: chests on a belt need a bar.
- A chest outside every port's 25 cells of logistic range does not exist for the robots, though they built it: 60 electric engines lay unseen for an hour.
- Home's iron ore is nearly gone at hour 11 (53,000 left of 279,000).
