# Run 25: space-only

One ship, *Quarry*, over Nauvis. Nothing ever stands on a planet, nothing comes up from one. **There is no stone in space**, so the
start holds a fixed 10,000 stone-equivalent and the run is about spending it well.

## In short
| | game `main` (steered by hand) | game `whole` (played by the scripts, with my hand on it where they stood still) |
|---|---|---|
| **stone used up, of 10,000** | **9,710** | **9,860** |
| what is left of it | 220 standing in ten furnaces and the refinery, 50 on belts, 20 a spare refinery | 120 standing in five furnaces and the refinery, 20 a spare refinery |
| technologies bought with stone | 12 | 13 (explosive rocketry too) |
| technologies known in all | 123 at hour 125 | **124 at hour 116** |
| flights, there and home | Gleba, Vulcanus twice, Fulgora | Gleba, Vulcanus |

No other technology on the list can be studied without either more stone or packs from the planets. Both are real games: no items by script. What was only tried on a free bench is marked BENCH.

**What comes next**, if someone goes on: play `play.sh` from start to end in one piece (each part has run, the whole never without a stop); try the shuttle for more carbon; order the ship so that a furnace is never the last one of its kind when five go into the purple packs.

## The start (changed, and why)
`fk sim start --kickoff --kit challenge/lua/start.lua`. The standard kit cannot begin in space (no rockets, no ground), so the kit is
replaced by a hub with six cargo bays and what stands in `lua/start.lua`: floor, belts, hands, panels, 18 collectors, 7 crushers, 10 electric
furnaces, 10 assemblers, 300 red circuits and small plates.
- Known from the start: steam power and electronics (as in the standard kit), and `oil-processing`, `space-platform`, `calcite-processing`, whose
  triggers can only fire on the ground (a pumped well, a rocket, mined calcite).
- Recipes switched on without their technology: ice melting, coal synthesis, the three advanced asteroid crushings. Their technologies cost
  Gleba's packs, and without them there is no copper, sulfur, calcite, water or coal in space at all.
- Everything else is studied with packs made aboard.

## The stone budget (stone-equivalent: brick 2, electric furnace 20, refinery 20, wall 10, rail 0.5)
Start: 2,700 stone + 3,550 bricks + 10 electric furnaces = 10,000. `python challenge/stone.py main` reads what is left and what it went into.

**Where it went in game `main` (read from the game at hour 110): 9,710 of the 10,000 used up in packs**; 220 stand in the ten furnaces and the refinery, 50 lie on belts, 20 are a spare refinery in the hold.
| | packs | stone | technologies |
|---|---|---|---|
| military (2 walls make 2.24 packs) | 880 | about 7,860 | flamethrower, refined flammables 1, land mine, defender, follower count 1, laser speed 1 and 2, laser damage 1, military 3, rocketry (10) |
| production (30 rails and a furnace make 3.36 packs) | 171 | about 1,850 | effect transmission, elevated rail (2) |

- How they were chosen: only technologies bought with these packs cost stone. One military pack costs about 9 stone, one purple pack about 10.5, so the cheapest hundreds were bought first. The next cheapest would have been explosive rocketry (about 900 stone).
- What was wasted: 55 military packs (about 490 stone) were left over. I ordered the last batch without seeing that rocketry was already finished. With them saved, explosive rocketry (90 packs with the labs' 12 %) would have been bought. As it stands it is 35 packs short, which is about 300 stone, and only about 50 is loose: nothing more can be bought with stone in `main`. 13 purple packs (about 135 stone) are left over too.
- Smelting stone in plain furnaces gave 1 brick for 2 stone. With productivity modules in the furnace the same stone gives 12 % more. The replay does that.

## How the ship works
- `make_ship.py` draws it: a north spine (assembly, fluids) and a south spine (crushers, furnaces). Each is a ring belt with a return belt inside.
- What the ring carries is a bill in a constant combinator; hands at the hub lay on what is short *and* in the hold. Each machine
  works only while the hub holds fewer than its limit (green wire, over the poles).
- Two free builders (u1, u2) take their recipe from a bill (red wire).
- Chunks: collectors and their hands are told by a decider which kinds the ring is short of, so no kind clogs the others.

## Rebuild
`challenge/play.sh FOLDER` is meant to play the whole run from nothing without a hand on it (about two hours of real time, some 110 game hours). All its parts have run with their last corrections except the first join from one to the next, so watch it: a standstill shows as blue packs that stop growing. It is these, in order: `play_all.sh` (to every oil and module improvement), `play_stone.sh` (spends the stone), the rest of the technologies, `play_fly.sh FOLDER gleba` (engines, rounds, there and home; also `vulcanus|fulgora`).
`drive.py` runs a game on and keeps the research queue (`research_play.txt` for the script, `research.txt` for `main`); `sync.py FOLDER STAGE` brings a ship to a drawing.
`saves/main_h128.zip` and `saves/whole_h116.zip` are the two ships as they stand at the end. To go on with one: start a game with the line under "The start", copy the file into its `planner/write/saves/`, then `python -m fk sim load main_h128 --folder ...` (tried, it runs).
Drawings: `python make_ship.py s1|s9|s11|s12|s13` (in `challenge/`), written to `out/`.

## What a real game did (game `main`, second start; no items by script, no player)
| game hour | what |
|---|---|
| 0–2 | first ship (`s1`), red and green packs; then the full ship `s9` with the oil chain |
| ~3 | 28 productivity modules in the oil chain and circuits, 18 more in the labs by hour 5 |
| 7–11 | **stood still for four hours**: the hold was full, so the return belts stopped. Cause: crushers make iron ore as long as copper is short, and nothing took it. Cure: two hands that throw overboard whatever is over its cap |
| 12–12.5 | 1,880 stone smelted to 940 bricks (54 slots of stone was a third of the hold, and military packs want bricks) |
| 16 | quick north ring and big hands (`s11`): plastic from 2.2 to 4.4 a minute |
| 23–25 | low density structure, ten more collectors round the bow (`s12`): carbon from 56 to 88 a minute |
| 33–50 | 40-odd productivity-2 modules, labs first |
| 50–55 | first military packs: seven stone technologies begun |
| 60 | rocket-silo (its use here is that floor can be made aboard: 160 made since) |
| 63 | engines and 34 guns on the real ship (`s13`) |
| 67.8–68.1 | **Nauvis → Gleba → Nauvis, nothing lost**, about 2,750 magazines used (`flight1.txt`) |
| 78.7–79.0 | **Nauvis → Vulcanus → Nauvis**, home but hurt: 6 guns, 4 collectors and 35 floor lost on the way out (`flight2.txt`). A hole in the bow cut the west ammunition belt, and the hold had no floor left to mend it with. The hub had mended nearly all of it an hour later |
| 85–110 | the stone: 880 military and 171 purple packs, twelve technologies |
| 97–101 | **stood still again**: the north ring's bill added up to more than the belt holds (rounds left from the flights, plus rails, stone and walls), and a full ring does not turn. Taking up 36 belts and laying them again freed it |
| 125 | **every technology that can be had in space without stone is studied**: 123 in all, counting the five known at the start |
| 125.6–125.8 | **Nauvis → Fulgora → Nauvis, nothing lost** (`flight3.txt`). Before it I lowered the ring's bill for plates and carbon so that 240 rounds had room on it: the guns stayed full the whole way |
| 127.8–128.1 | **Nauvis → Vulcanus → Nauvis again, this time nothing lost** (`flight4.txt`), about 3,000 magazines. Same ship as at hour 78; the difference is the room kept on the ring for rounds |

## The replay (game `again`): is the run rebuildable?
`play_all.sh` ran from an empty start at 21:21. I put right four things by hand while it ran, and each is now in the script: the last assemblers were never ordered, poles and pipes ran out twice, and floor ghosts were forgotten. It stood at stage `s12` at game hour 34 (first run: 25) with the better modules in by about hour 43 (first run: 50).
`play_stone.sh` then smelted too much stone, because it looked only every ten game minutes; it now looks every minute. From there the replay was steered by hand to hour 75 (66 technologies, 780 military packs, 1,310 bricks unspent). **There I stopped its server to free the processor, and stopping does not save: the game is lost.** `fk sim save NAME --folder .game/X` comes first.

**Second replay (game `whole`): `play.sh` from nothing, meant to run with no hand on it.** Two false starts first, both cured in the script:
- the builder of better assemblers ran out of plain ones, so nine machines were never built and the ship stood still from hour 6;
- the first productivity modules ate the 285 red circuits of the starting kit before advanced oil was studied. **That is a deadlock**: no cracking, so no plastic, so no red circuits, so no blue packs to study it with. Advanced oil must come first.

The third start (23:03 UTC) ran untouched to hour 39. After that it stood still four times and I mended it each time (one of those by going back to its own save), ended a loop that would have waited for ever at hour 51, and put the stone technologies first in the queue at hour 94 to be sure of them. So **it is not a hands-off run**. Every cure is now in the script. The corrected `play_stone.sh` was then played on a copy (game `test`), from the save before any stone is touched, **with no hand on it**: hour 28 to 38.8, all stone spent, 916 military and 159 purple packs. The whole of `play.sh` has not been played in one piece. What went wrong:
- hour 36: the last steel furnace stood still. **One odd piece of stone left in a furnace that has smelted bricks blocks it for good** (a brick wants two). `lua/unjam.lua` asks the hub to take it out. (I first blamed the five furnaces that go into the purple packs, all three for steel among them, and went back to the game's own save at hour 29; the ten lost hours are not in the clock.)
- hour 45: the hold filled up with 4,449 iron ore, because five furnaces fewer smelt less than the crushers make and two hands cannot throw that much overboard. Higher limit for plates, and 1,500 rounds ordered to use them.
- hour 45: military packs had stopped at 520 for want of plain rounds, which had dropped out of the builder's order.
- hour 89, after the flight: **the north ring overfull again** (1,008 things on it, 242 of them rounds, four hours lost). The script put the full bill back while the rounds were still on the belt. 40 belts taken up and laid again freed it. `play_fly.sh` now leaves the smaller bill in place; on the bench the ship made its 202 blue packs an hour with it.

**Its stone: 9,860 of 10,000 used up** at hour 51, for 924 military and 168 purple packs; 120 stand in five furnaces and the refinery, 20 are the spare refinery. They bought 13 stone technologies, one more than `main`; 13 military and 11 purple packs were left over (`main`: 55 and 13).

It is faster than both games before it:
| | `main` | `again` | `whole` |
|---|---|---|---|
| quick north ring (`s11`) | h16 | | h7 |
| twelve more collectors (`s12`) | h25 | h34 | h20 |
| all better modules in | h50 | h43 | h28 |
| stone smelted, first military packs | h50–55 | | h29 (775 stone kept for rails, 4,558 bricks) |
| all stone spent | h110 | | h51 |
| engines and guns on (`s13`) | h63 | | h76 |
| first Gleba and back, nothing lost | h68 | | h82.6–82.9 (`flight5.txt`) |
| every technology within reach | h125 (123) | | h116 (124) |
| Vulcanus and back, nothing lost | h128 | | h118.8–119.1 (`flight6.txt`), by the corrected `play_fly.sh`; an hour later the ring still turned and 184 blue packs had been made |

## What was learnt (measured in the game)
- **A mixed ring hands things out in bunches.** 40 of one thing pass in five seconds, then none for a minute, so an ordinary hand takes a few and the machine starves beside a full hold. Big hands on what comes in bulk doubled the oil chain.
- **Carbon is the currency.** 11 carbonic chunks a minute is all that drifts past over Nauvis; that is 85–90 carbon, 18–20 coal, 6 plastic, about 3 blue packs a minute.
- **Sulfur has to be kept back for the blue packs** (they need one in two packs, coal eats the rest): coal is made only while the hold has more than 15.
- **The south's two hands into the hub are the next limit** (about 360 things a minute). When floor or guns are being made, plates jam that belt and carbon with it. The two furnaces nearest the hub now take ore off the return belt itself.
- **Better-quality packs count for more research** (measured on a bench copy of `main`, one lab, five of each): an uncommon pack is two units, a rare one three. It does not stretch the stone here: a military pack is only uncommon if its walls, grenades *and* rounds all are, there is no recycler in space, and two quality-2 modules at the wall machine would turn about 4 walls in 100. By my reckoning that is worth 4 % more military research, and the next technology is 14 % away.
- A paste resets settings: limits belong in `make_ship.py`.

## Flight, on the bench (BENCH: free items, all technologies given except weapon levels above 2)
- `s10`, rounds made at the tip and laid by two hands: torn apart before Gleba (19 of 30 guns, 660 floor lost).
- 3,000 magazines in the hold, carried by the north ring to its tip and laid from there on the belt round the ship: reached Gleba with 28 of 30 guns, came home with 24.
- `s13`, 34 guns between 23 collectors: **Nauvis to Gleba in about 7 minutes with nothing lost**, about 1,450 magazines used.
- The same ship on the bench also went to Vulcanus and back, and to Fulgora and back, with nothing lost, on some 3,100 magazines a round trip. The real one did worse to Vulcanus: its guns ran low sooner. Its ring is fuller, so probably fewer rounds reach the tip (not measured).
- Lying at Gleba costs 57 magazines a minute and the ship makes 24: it cannot stay there.
- **More carbon by moving** (bench copy of `main` at hour 128, one hour of each): in orbit the ship takes in 550 carbonic chunks an hour and makes 416 plastic; shuttling towards Gleba and turning back at a fifth of the way it takes in about 760 and makes 512. Plastic is what limits blue packs: by my reckoning 416 is good for about 170 blue an hour and 512 for about 210. Both runs made 202, because that is all one blue-pack machine can do (3.36 a minute) and the orbit run was still living on red circuits in the hold. The shuttle costs about 33 rounds a minute, slightly more than the ship makes; turning back at 15 % of the way costs about 12. So a shuttle could be worth some 20 % more science. Not tried in a real game.
- A second blue-pack machine (the idle builder u2, no modules) made it worse in orbit: 166 an hour. It takes red circuits from the machine that has the modules.
