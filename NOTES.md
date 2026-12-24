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
| p12 | shops on the ring, panels, guns, magazines, floor, landing pad, the station Ember | in work |

## Drawn only, not yet played
- `s15_em` (em.fk): electromagnetic works, routed by the toolkit without findings. `s16a_refined`: refined concrete.
