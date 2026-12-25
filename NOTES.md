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
| s07c | copper from the far west field, taps, rocket fuel; ten forts guard the mine | 15h15 |
| s07d | second mining row in the west | 15h37 |
| s07e | 240 solar panels (the reactor's cells were running down; 54 left since, steady) | 17h07 |
| s07f | 60 turrets round home after an attack that cost 236 pieces; the west has its own robots and its own depot | 18h47 |
| s08 | silo; first rocket launched at about 22h40; the station stands in orbit | being played |

| s09 | requester chests, the east street (21 machines), second depot | about 31.4 h |
| s10 / s10b | the Swift complete (43.9 h), its first flight, the landing on Fulgora | 52.3 h |
| s10c | camp and scrap works stand, recycling learnt | 52.7 h |
| s11b / s11c | Fulgora's recyclers with quality modules, holmium learnt, the quality workshop | 60 h, being played |

## Fulgora and the quality goods (real run)
- The first landing (52.3 h) was played three times, each from the play tool's own checkpoint at the landing: twice the Swift was lost on the way home. Not one straight run, then.
  Causes: over Fulgora it fires some 1,300 rounds an hour and makes 475; and one plain hand cannot feed a turret as fast as it fires (lost with 347 rounds in the hub).
  Cure: turret hands made fast ones, all goods dropped at once, away within two minutes. A crossing takes 2.5 minutes and 400 to 500 rounds.
- Later it hung over Fulgora without ice (no ice, no fuel) and came home with 52 rounds. A collector that catches two kinds fills with the one nobody takes: left now metal only, right ice only.
- Scrap works: 14 drills, 19 recyclers, 56 quality modules, since 59.5 h 56 second quality modules (made on Fulgora) in their place.
- Quality workshop (`fquality.py`, `lua/fq_more.lua`): uncommon and rare wheels, one wheel that makes second quality modules out of plenty, one recycler (uncommon) that turns surplus
  processing units back into circuits. By 60.3 h it had made 13 uncommon recyclers, **one rare recycler**, 7 uncommon quality modules, one **rare quality module**, one uncommon second quality module.
- Epic and legendary stay shut: epic-quality needs Gleba's packs, and Gleba has not been reached.

First quality goods of the real run (counted at 45.3 h): uncommon copper-cable 2, engine-unit 8, flying-robot-frame 4; **rare** engine-unit 1,
flying-robot-frame 2. They come from two quality modules in each machine of the east street; nothing has a use for them yet.

At about 45 h the east iron mine fell (42 turrets, 10 of 16 drills, the port at 202) and iron stood at nothing for an hour. The middle port had no power:
a medium pole at (156,-67) was missing. With that pole home's builders got through and put it back up; iron came back from 0 to 12,500 an hour by 47.9 h.

`lua/holdbuild.lua` was used once on the Swift: the hub held 18 floor tiles and did not lay them, so the script laid each one for one tile taken out of the hub.

## Drawn, and partly tried on a free bench (`.game/bench`: goods given, technologies known)
- s09 requester chests and the east street; s10 ship and Fulgora; s11 Fulgora at work; s12 Gleba; s13 Gleba's packs home and epic quality. None of these has been finished in the real run.
- Fulgora works, one hour on the bench: 141 electromagnetic packs, 3 electromagnetic plants, 100 rocket parts; quality modules in the scrap recyclers gave
  uncommon and rare goods, a few epic, one legendary processing unit.
- Fulgora landing (`bland.plan`): the drop, the camp, the robots, the scrap works, all built from the ship's cargo.
- Gleba landing (`gland.plan`: real nests, real robots, the hold given free): the camp stands, the nest is taken, the technologies up to the agricultural pack are learnt, six chambers stand.
  With spares for two big poles that attackers took, four more turrets, and no more than six chambers (more eat the eggs the breeder needs):
  **1,072 agricultural packs** in the 40 minutes after the landing was done, eggs breeding.
- Gleba works (`gleba.py`), 40 minutes on the bench: 720 agricultural packs. It needs: whole plots of soil (3x3 of the right tile, not just its centre), jelly and mash
  burnt in the boilers so that every fruit is processed for its seeds, the breeder's eggs led back to its own chest first, and the egg machines laid only when bioflux flows.

## The west mine (what went wrong, and the way round)
- Home copper wore out at about 14 h. The far west field (8.6 million) lies between nests at (-415,160) and (-470,270).
- Without guard: lost in minutes. With 20 turrets loaded by hand orders: stood about an hour, 360 killed, then lost.
- Turrets set ever nearer to the nests: small worms reach further (25) than gun turrets (18) and killed all forty construction robots.
- Now: ten forts (iron chest, four hands, four turrets) out of the worms' reach, chests filled before the mine runs. It has held for eight game hours: at least 748 killed, one turret lost.
- Builders flying home to west died over the nests (40, then 80). So the port that joined the two networks was taken out; a belt carries rounds, turrets and robots to a depot there.

## Holding home (24 to 26 h, several tries)
- 60 home turrets were not enough: waves came from nests at (120,0) and (240,-120), and at (-80,80).
- Turrets with ten magazines are empty after eight seconds of fire. They fell with full health research because rounds ran out, not for want of damage.
- Now: 124 home turrets on every side, filled to 30 magazines (`lua/fort2.lua`), one machine that only makes rounds (some 2,000 an hour), and the east mine cut
  off as a network of its own, with its own builders, fed by a depot belt. Home's builders had flown past the nests to the mine and died, 95 of them in half an hour.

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

- The silo takes a platform's starter pack, and later all its cargo, only with its "automatic requests from space platforms" switch on
  (`lua/autosilo.lua`). In the first run it was switched on by hand between two plan lines; for a rebuild the line belongs before `platform.lua create`.
- A starter pack takes 60 floor tiles to make, and the ship needs 258 more at 20 steel each: floor is the ship's biggest cost.

## Not strictly by hand
- Everything is placed as ghosts and built by robots; no item is created by script in the real run. The `lua/` files marked "bench only" run on a separate
  game (`.game/bench`). The others read, or write what a player's windows would: requests, timetables, a decon with a filter, the silo's switch, a spidertron's orders and name.
- `lua/mined.lua` marks a technology known (see "A decision to know about"). `lua/spider.lua` puts the spidertron into and out of rocket and ship.
- Output hands use logistic conditions, some before circuit-network was researched (in stages 1 to 4): the toolkit pastes them, a player's screen may not offer them yet.

## Oil is the ceiling (55 h)
The three wells are at their least yield (20 % each); no other oil lies in the charted land. Plastic, red circuits, processing units and rockets all hang on some
7 petroleum a second. At 52.8 h by hand: both light-oil crackers always on, three of the solid-fuel plants (32.5,-20.5 / 36.5,-36.5 / 29.5,-28.5) taken down (2,400 solid fuel in store),
and 40 productivity modules put along the chain (refineries, plastic, one cracker, red circuits, processing units, low density structure, the silo).
Speed modules (20) went into the circuit and cable machines.
