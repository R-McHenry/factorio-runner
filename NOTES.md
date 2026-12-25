# Run 30: Fulgora start

**Rebuild:** `challenge/start.sh .game/main`, `challenge/make_all.sh`, then `challenge/run p01 p02 ...` in order (each plan starts from the save of the one before; about a minute of real time per game hour).

## The start (kit/fulgora.lua)
- The standard kit lands on Fulgora, on the vault island round -46,-100: 47 million scrap in reach, oil sea all round. The map's own first island (0,0) has no scrap. The seed is the kit's.
- Changed against the standard kit: `planet-discovery-fulgora` known, `ice-melting` recipe enabled (the only water), and 2 recyclers, 4 lightning rods, 18 accumulators more. The three crude wells of the standard kit stay: without them neither the oil trigger nor the first petroleum exists here.
- `world.json` is edited after the kickoff so that every fk command works on `fulgora`.

## What the game showed
- The ruins are loot: about 1,100 scrap, 500 steel, 700 stone, cable and gears. Robots mining the vault fires the `recycling` trigger.
- **One ring belt is the whole factory**: scrap recyclers and voiders feed it, assemblers' hands take what their recipe needs, and what passes everybody goes through recyclers at the end and comes round again as plates, cable, circuits. Gears become iron, structures become copper.
- Iron plates are the scarce thing. Every maker needs a stock limit (the output hand reads the robots' network: `limit()` in lib.py), or 84 drills eat all of it.
- Storage chests at makers need a filter, or robots fill them with junk and the maker stands still.
- Lightning: 22 rods give 1 to 1.5 MW on average with 20 accumulators; the accumulators are the limit (300 kW each while a rod holds a charge).
- `carry`: only one at a time into one chest. A changed recipe leaves a stranger in a hand: bring exact amounts.
- The reactor needs its red wire laid by a plan line; with it one fuel cell lasts 40 minutes and more at 4 MW, without it 200 seconds. A hand takes the spent cells out (a reactor with fifty in it stops).
- A layout pasted again lists every pole: one that still named the pole under the silo ordered the silo down.
- A landing pad stands on even places only (centre x and y even).
- `made X` counts from the start of the run: with six panels of the kit in store the maker stops at its limit before `made 11`. Use `have`.
- Give robots two minutes between a `decon` and a paste on the same ground.
- **Over Fulgora middling asteroids drift into a platform that stands still.** A half built station without guns is eaten faster than it grows (first launch: 388 of 460 floor tiles missing after an hour). On a free bench four turrets held for about an hour on 1,000 piercing magazines; carbon was plentiful (213 chunks in 75 minutes for four collectors, enough for 10,000 packs).

## Stages (game time at the save, all played in the real game unless said otherwise)
| plan | what | save at |
|---|---|---|
| p01-p04 | power, ring, drills, labs, red and green science | 1h |
| p05-p08 | oil, sulfur, reactor on melted ice, ring gate, first 20 blue packs | 3h52 |
| p09 | second blue pair, robots' research | 4h37 |
| p10 | steel chests, passive chests, chemical plants, oil block, electric engines, stock off the ring | 4h58 |
| p11 | rocket silo made and built, first rocket's fifty parts | 10h23 |
| p12 | shops on the ring, panels, landing pad; plays on from p11, save `p12a` | 15h02 |
| p12c | 24 gun turrets and 1,200 magazines first (from p12a) | 15h59 |
| p12b | **Ember** launched (from p12c): 1,465 space packs in 50 minutes, 1,078 on the ground at the save `p12e`; then given up | 16h52 |
| p13 | request chests; yellow, purple and electromagnetic science; Ember scuttled. **All seven sciences of Fulgora made in the real game** | 20h47 |
| p14 | three workshops fed by robots alone; floor, guns and parts for the second ship; save `p14a` | 28h41 |
| p14b | Wren went up whole (36h30) and made about 1,900 space packs; at 39h the kit's uranium ended, the base was dark for three hours, no rockets flew, and asteroids took half the ship. Saves `p14c` (570 floor in stock, nothing launched) and `p14h` (hub full) stay | given up at 49h |
| p14d | from `p14h`, Wren again with power that lasts (solid fuel): whole within the hour, but her ten guns ate about 1,800 magazines an hour and stood empty at 39h | given up at 42h |
| p14e | from `p14c`: power, 40 accumulators, every item of the outpost, 1,000 low density structures laid by; saves `p14d1`, `p14e` | 52h33 |
| p14f | the bare hub takes in ship, outpost, spidertron and 1,400 magazines: 53 rockets in two and a quarter hours, 40 floor tiles lost | 56h19 |
| p15 | the ship built in one minute from the full hub, off to Nauvis two minutes later; 1,150 magazines at the start, about 90 left at the other end, no tile and no gun lost | 56h23 |
| p16 | the spidertron dropped, pad and port out of its trunk, the whole outpost built in 23 minutes; **military science, the eighth, made on Nauvis**; save `p16a` | 56h53 |
| p17 | the second freighter, Robin: parts of a silo and science packs for Nauvis | in work |

Rebuild order: p01 .. p11, p12, p12c, p12b, p13, p14, p14b (to its save `p14c`), p14e, p14f, p15, p16, p17 .. p22; then see "Rebuild order after p22".

## The second ship, Wren (make_s20.py)
- Ember burned 25 rounds a minute over Fulgora and the base lifts about 13 (low density structure, 6.5 a minute out of the scrap, is the limit). So Wren catches **metallic** chunks as well, smelts the ore in two electric furnaces and presses her own magazines. On the bench (free goods) she stood 28 minutes over Fulgora without a scratch and made 400 packs.
- Flying is another matter. Benches, free goods, Fulgora to Nauvis: five guns, 1,800 magazines: lost. Eight guns on an ammunition belt across the bow and three behind, 1,200 to 1,800 magazines, speed held near 35: arrived whole. With 1,200 piercing magazines she went on to Vulcanus and stood there.
- Her valve on the fuel reads her speed from the hub (signal S), wired by `lua/helm.lua` every two minutes while she grows.

## What did not work, and what was done
- A changed recipe in a workshop leaves the old item in its hand for ever: the plans take the hand up (`decon`) a minute before each change.
- Every shop chest needs room (bar 20): repair packs filled one and the pipes after them could not get out.
- Purple was first drawn over yellow's assemblers; the paste took them down without a word in the log.
- The router called three nets of em.fk routed though it laid nothing (a tap without a rate): `_s15b_pipes` lays them by hand. The offshore pump's place came from ground.txt.
- Passive chests, request chests and steel chests eat each other's stock: steel, passive, steel, requester is the order that works.
- The surface of a new platform takes the first free number: after Ember was scuttled Wren stands on platform-1 again.

## Power
The kit's 100 cells were gone at 39h. Since then (played for real, p14e): `s24_solidfuel` makes solid fuel from the petroleum the refinery could not get rid of, `_s22_boilers` burns it in two boilers in the places of the two heat exchangers, and `s25_accus` adds 40 accumulators. Steam of a boiler takes three times the water a joule that the reactor's took, and water is ice out of scrap (about 14 a minute): the accumulators matter more than the boilers, for the rods catch more than they could hold. With both, no dark minute, and scrap went from 277 to 490 a minute.

## A ship over Fulgora costs more than she makes
A medium asteroid takes eight plain magazines. Ten guns fire at all that comes near and burn 30 magazines a minute; a rocket every four to five minutes brings 100 magazines, or plates for 250. So the hub is filled first, without a gun on it, the ship is built last, and she leaves for Nauvis, where only small chunks fly.

## Circuits
The robots' stock of electronic circuits came from the loot and ran out at 40h; everything the ring made went into the recycler at its end (150,000 of them). `s27_circuits` turns the copper cable's shelf on the ring into one for circuits: 1,500 in half an hour.

## Drawn and benched, not yet played for real
- (now real) `make_n1.py`: an outpost on Nauvis (coal, iron, copper, stone by drills into chests, the rest by robots; steam by the lake at -42,-29; military science, six labs). Bench with free goods over Nauvis: the spidertron dropped, pad and port out of its trunk, everything built, power up, packs start. `p15` loads the ship and boards the spidertron, `p16` lands.
- `lua/handover.lua` moves robots from the spidertron's trunk into the first roboport by script, as a hand would: nothing is made, but it is not a robot's work.

## Vulcanus and metallurgic science (p22 to p26, played for real, 85h to 134h)
- p22/p23: the spidertron landed on Vulcanus from Wren (85h), pad, ports, power; Robin brought the machines at about 101h. Robots digging `big-volcanic-rock` and `huge-volcanic-rock` give the tungsten and trigger the research; acid from one geyser makes tungsten carbide; lava through one pump feeds foundries. The first big mining drill opens the tungsten plate.
- **The ninth science, metallurgic, was made at about 111h and used: asteroid reprocessing (500 packs of five kinds) finished at about 134h.** All the ore came out of rocks: `lua/vwalk.lua` walks the spidertron from rock to rock (2,300 ore on one walk), later into the demolishers' ground, turning home when a worm comes within 55 tiles.
- A rocket silo made and built on Vulcanus (its last steel cast there in a foundry); it lifted the spidertron onto Robin at 134h.
- What jammed: a ship's hold full to the last slot stops its own presses (59 slots; `lua/bow.lua` throws the surplus overboard); foundries stop when their stone chest is full (`lua/lava.lua`); a ship that empties its carbon into a pad has no fuel to leave with (`lua/carbon.lua` lets only the spare down).

## What scripts do that a player's hand would do (no item is ever made by script)
There is no player character, so some handling is done by small scripts that only move items which exist: `cargo.lua` packs a mixed rocket out of the robots' chests, `portfill.lua`/`portdraw.lua` put robots into and take them out of roboports, `unload.lua`/`setdown.lua` empty the spidertron's trunk into the robots' network, `bow.lua`/`lee.lua` set crusher recipes and filters and throw surplus overboard, `vwalk.lua`/`gwalk.lua` steer the spidertron. Destroying surplus (overboard, into lava) happens too.

## Gleba and agricultural science (p26 to p37, played for real, 145h on)
**The tenth science, agricultural, was made in the real game at 151.2h (p31: 48 packs) and used on Gleba itself: `tree-seeding` researched at about 155h (p34), then `carbon-fiber` (500 units) begun.**
- p27, p27b, p28: Robin's loads, the spidertron back from Vulcanus by way of Nauvis, landed on Gleba at 145h; pad, port, power, processors by its robots; the farming techs open by real harvests.
- Raids give the first eggs, the breeder does the rest (30 nutrients an egg). Packs spoil in an hour and Gleba has no silo, so three labs stand beside the plant and the other four colours come by ship (p32).
- `g9_farm` (p34): one agricultural tower on natural yumako soil at (-18.5,221.5), 25 trees, 12 panels, a chest of seeds and one of fruit; the spidertron carries 2,000 and more yumako a trip. Before that the wild groves were picked bare within ten hours: they do not grow again.
- `lua/gwalk.lua` is the whole foreman there: fruit, seeds, eggs (stale ones thrown out before they hatch), breeder and pack chamber fed in turn, raids, guard.

### What went wrong on Gleba, and what cured it
| play | what happened | cure |
|---|---|---|
| p29 | a shelf of eggs hatched, 31 wrigglers, spidertron dead | eggs over 55 % (beyond two) or 80 % spoiled are thrown away |
| p30 | grove at 390 tiles beside strafers; spidertron dead, then the whole place trampled | goals no farther than 475, 80 from every nest, also nests only an earlier play has seen |
| p31 | 23 eggs bred and thrown away, no nutrients for bioflux; one requester chest short stopped the flux chamber without a word | breeder fed only below a stock of eggs; two seed chests given up |
| p32 | 48 packs spoiled while the labs were on the way; the raid's only egg went into a pack | packs only from the third spare egg on |
| p33 | hands of the labs the wrong way round (`L.ins` names the side it takes from) | turned |
| p34 | seeds (ten a slot) filled the mash shelf and stopped the plant | the trunk takes them, for sowing |
| p34, p35 | ten turrets set by a nest without rounds: dead within a minute | the rounds are in the ghost (`insert_plan`) |
| p34, p36 | a medium stomper (8,000 health) woken by the flight path follows home and tramples everything, ten turrets or not | the way goes round every enemy unit by 60 tiles; from a raid home by a long loop |

A raid only where nobody stands guard (the walker counts units within 48 tiles).

## Rebuild order after p22
p22 (save p22b by hand, 88h32), p23 (p23a, 109h36), p24 (p24b p24c p24d, 118h37), p25 (p25a p25b, 133h08), p26 (p26a, 137h13), p27 (p27n, 141h24), p27b (p27c, p27a, 145h35), p28 (p28b, 147h46), p29 (checkpoint at 150.82h as `p29c`), p31 (p31b, 151.6h), p32 (checkpoint 154.21h as `p32s`), p33 (p33a, 154.87h), p34 (p34a 155.35h, p34b, p34c 158.2h), p35 (p35a; checkpoint 160.10h as `p35s`), p36 (p36a, 160.5h), p37 (p37a, renewed by `guard.sh`). p30 is a dead branch. "By hand" means `./fg sim save NAME` while the play runs; `python3 ckpt.py N` lists checkpoints with their hours, `ckpt.py PLAY NAME` makes one a save. The plays also had orders by hand while they ran (ship trips by `lua/hop.lua`, `loads.sh`, `courier.sh`, pastes of g8 to g11, `lua/sp3.lua`, `lua/rq.lua`): a replay needs them at about the same hours.
