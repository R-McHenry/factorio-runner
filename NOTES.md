# Run 24, legendary

Aim: quality as the goal. Legendary needs 85 technologies and ten science packs over five planets; rare needs only red and
green (quality-module), epic needs Gleba's packs too.

## Where it stands (real run, `.game/main`)
| stage | what | game time reached |
|---|---|---|
| s01 | reactor plant, first wheel, kit's ore melted | 0h09 |
| s02 | lab, 35 red packs, electric drills, coal and iron rows | 0h30 |
| s03 | copper row, mall, red and green packs, 4 labs | 0h53 |
| s04 | steel, brick, stone, ten labs, assembling-machine-2 | 1h21 |
| s05 | oil, plastic, sulfur, red circuits, blue packs (first at 2h27) | 2h27 |
| s06 | blue research to logistic robotics, provider chests | researched by 5h50; being replayed after a mall fix |

No quality item has been made yet.

## Only drawn, not yet run
- s07: advanced oil, lubricant, acid, rocket fuel, processing units, robot frames, low density structure, steel line, circuit block, steam tanks.
- s08: silo, starter pack, a small station for white packs, landing pad.

## How to rebuild
`./all.sh` writes every layout and plan (from s01.py ... in order). Then, with `python -m fk sim start --kickoff --folder .game/main`, play
s01.plan, s02.plan ... in order with `fk sim play challenge/sNN.plan --folder .game/main`; each starts from the save the one before left.
`plant.fkp` comes from `make_power.py` (router), which needs `stands.json` and `ground.txt`, both kept here.

## The ship, on the bench only (`ship.py`, `lua/benchship.lua`, `lua/collectors.lua`)
Swift: 318 floor tiles, 5 gun turrets, 2 collectors, 3 crushers, one thruster, 10 solar panels, no belts: every hand works from the hub.
It makes its own fuel, plates and rounds. Free parts, private bench, one flight each, Nauvis to Vulcanus:
| weapon research | result |
|---|---|
| none | lost at about 74 % |
| damage 2, firing speed 2 | lost at about 89 % |
| damage 4, firing speed 4 | arrived, hub and floor unhurt, 48 magazines left of about 430; no rounds left for the way home |
One flight proves little; to be repeated, with more rounds. Hands cannot take from cargo bays on a platform, only from the hub.

## The wheel
`gen.py` writes .fkp files itself. One requester chest in the middle, a hand each way, four machines round it, set so that neighbours can
hand goods straight on (`give`) and share output chests at the corners (`out`). The kit has ten requester chests and no more can be made
before logistic-system, which costs white packs, so each one feeds up to four machines.

## What was learned
- A hand that holds what the new recipe does not take blocks the machine for good: lift the hand, change the recipe, set it again (`swap`).
- A paste cuts any copper wire between two listed poles that the file leaves out. `wires.json` keeps them all, to be said again.
- "Built" is not "powered": gen.py now names every electric piece out of reach of a pole.
- A machine without a stock limit eats the base: 1,190 pipes took the iron the inserters needed. Every output hand has a logistic condition.
- Fifty robots carry about 5 items a second over 50 cells. Plates come by belt; robots do the short rest.
- `fk sim play` resumes from a checkpoint even when the save it starts from was made again: use --fresh then.
- Recipes in 2.1 differ from memory (medium poles take cable): the mall helper reads them from the game's data.
- The kit's reactor burns a cell in 200 s whatever is drawn; with 3 MW used much of its heat is lost. Steam tanks are drawn for that (s07).

## Not strictly by hand
- Everything is placed as ghosts and built by robots; nothing is created by script. `lua/` files read the game only, `fluidports.lua` and
  tests run on a separate bench (`.game/bench`).
- Output hands use logistic conditions, some before circuit-network was researched (in stages 1 to 4): the toolkit pastes them, a player's screen may not offer them yet.
