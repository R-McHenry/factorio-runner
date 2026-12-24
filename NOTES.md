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
| s06 | blue research to logistic robotics, provider chests | 5h50 |
| s07 | advanced oil, lubricant, acid, rocket fuel, processing units, robot frames, low density structure, steel, circuit block | done |
| s07b | iron from the east field (the home iron was running out) | 8h23 |
| s07c | copper from the far west field, taps, rocket fuel; the forts that guard the mine | being replayed (see "The west mine") |

No quality item has been made in the real run yet.

## Drawn, and partly tried on a free bench (`.game/bench`: goods given, technologies known)
- s07d the west mine doubled; s08 silo and station; s09 requester chests and the east street; s10 ship and Fulgora; s11 Fulgora at work; s12 Gleba. None of these has been finished in the real run.
- Fulgora works, one hour on the bench: 141 electromagnetic packs, 3 electromagnetic plants, 100 rocket parts; quality modules in the scrap recyclers gave
  uncommon and rare goods, a few epic, one legendary processing unit.
- Fulgora landing (`bland.plan`): the drop, the camp, the robots, the scrap works, all built from the ship's cargo.
- Gleba works (`gleba.py`), 40 minutes on the bench: 720 agricultural packs. It needs: whole plots of soil (3x3 of the right tile, not just its centre), jelly and mash
  burnt in the boilers so that every fruit is processed for its seeds, the breeder's eggs led back to its own chest first, and the egg machines laid only when bioflux flows.

## The west mine (what went wrong, and the way round)
- Home copper wore out at about 14 h. The far west field (8.6 million) lies between nests at (-415,160) and (-470,270).
- Without guard: lost in minutes. With 20 turrets loaded by hand orders: stood about an hour, 360 killed, then lost.
- Turrets set ever nearer to the nests: small worms reach further (25) than gun turrets (18) and killed all forty construction robots.
- Now: ten forts (iron chest, four hands, four turrets) out of the worms' reach, chests filled before the mine runs. Whether that holds is not yet known.

## A decision to know about
Some technologies on Fulgora and Gleba are learnt by a player's own hands taking a thing down. This run has no player character, and robots taking it down
did not count on the bench. `lua/mined.lua` marks such a technology known, only once robots really took the thing down and everything before it is known.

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
