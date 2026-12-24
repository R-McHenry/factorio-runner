# Run 02: sushi

Every production machine eats from a belt that carries many items at once. No belt carries one item for one machine.

## To rebuild everything

`./build.sh` writes every layout into `out/`. Then play the plans in order: `./play.sh o1`, `o2`, `o3`, ... (`play.sh` checks the plan,
plays it `--fresh` on `.game/main`, and prints what matters). Each plan starts from the save the one before it made. `./rings.sh` reads
what lies on each ring and which machines wait.

| file | what it is |
|---|---|
| `sushi.py` | the generator: rings, hands with filters, limits, guard, poles, wires |
| `plant.fk`, `make_plant.py` | the kit's reactor, exchangers, turbines |
| `make_core.py` | ring 1: ore to plates, gears, circuits, red and green science, steel, the first mall |
| `make_black.py` | ring 2: coal and stone, lifted onto the other rings |
| `make_blue.py` | ring 3: iron and copper again, engines, red circuits, blue science, the second mall |
| `oil.fk`, `make_oil.py` | pumpjacks, refineries, plastic and sulfur plants (routed by the toolkit) |
| `make_all.py` | all of it as one file, `out/base.fkp`, pasted over itself as it grows |

## How a sushi ring works here

- A closed loop of yellow belt, machines on both outer sides and inside. A hand puts an item on only while there is little of it.
- **Count locally.** The ring is cut into stretches of 7 belts joined by green wire; a hand reads the stretch it drops on. A count of the
  whole ring (the first try) let items bunch into one slug, and the rest of the ring starved.
- **Guard.** One belt reads the whole ring; a constant combinator takes the limit of every item off; a decider passes only the excess
  onto the red wire that all limited hands and drills read. Excess blocks its own maker.
- Every hand has filters. A hand without them picks up the wrong item once and holds it for ever.
- Each eater stands just downstream of its maker: flow past a point is density x 1.875 tiles/s, 15 items/s for the whole belt.
- Never feed a ring before it is closed: the count is wrong and it overfills.
- Drills need `circuit_read_resources=false`, or the ore under them counts as items on the belt.
- Hands that must not deadlock: makers of cable and gears have fast output hands.

## Tried and failed

- A count of the whole ring only: slugs, starvation.
- Robots taking a full belt up to empty it: slow, and it fills every store.
- Taking away the robots' coal before the black ring turned: the furnaces went out.
- Resuming plays from checkpoints after a layout changed: the old layout stood in the game. An hour lost.

## What the game did (saves and game time)

See the log at the end; "stands" means built by robots in the played save, "drawn" means a layout exists and nothing more.

| save | game time | what stands |
|---|---|---|
| o1 | 0h25 | the kit's reactor; the core ring closed; red science |
| o2 | 0h39 | the whole core ring: 19 electric drills, 16 furnaces, 6 labs, red and green |
| o3 | 1h05 | steel and poles on the core; the black ring (coal, stone); the blue ring's belts and most of its machines |
| o4 | 3h44 | the blue ring whole, 3 wells, 2 refineries, plastic, sulfur, red circuits; **blue science** made and studied; 127 turrets in stock |
