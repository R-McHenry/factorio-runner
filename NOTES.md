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
