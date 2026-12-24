# Run 06: trains from the start

One Factorio 2.1.28 Space Age run, played by robots and build commands, with no player character.
The job began 19:57 UTC on 24 December 2026. Rail is the base's main transport.

## How to read this
**Played** means it happened in the real game (`.game/main`). **Drawn** means it exists only as a plan or script.
Bench tests ran in a separate free game (`.game/survey`: everything researched, items free). Nothing from it entered the real run.

## Where it stands (played)
See the log at the bottom for the latest minute.

- Railway researched at game minute 106, stations and signals at 121. Line 1 was laid by about minute 194, and the first robot-built trains ran at minute 188.
- The Line: a one-way ring drawn as double track, eastbound y=55, westbound y=51, with a teardrop at each end (x -50 and x 308).
  Stub stations hang off its outer sides: south stubs end at y 98, north stubs at y 8, 32 tiles apart.
- Trains are loco, wagon, wagon, loco. Each stop has a train limit of 1. A fuel interrupt sends trains to the Coal mine, where hands refuel them.
- Stations: Fe mine 291N, Coal mine 73S, Fe smelter 105S, Iron 137S, Cu mine -33N, Cu smelter 169S, Copper 201S, Red-green works 175N.
- Home (around 0,0): fission kit plant, parts pods, near smelter rows, first labs.

## Rebuilding
Saves are lost with the machine. Run in this order: `s1_home.py`, `s2_rail.py`, `s3_copper.py`, `s4_redgreen.py`, then later stages.
Each script holds its functions; the calls were given one at a time from the shell as the stock allowed
(`python challenge/sN.py "call()"`), so the scripts are the parts and the log is the order.
- `tf/`: my game link, blueprint maker, line and station drawing, spidertron builder, state overview.
- `make_plant.py`, `make_chem.py`, `make_blue.py`: factory blocks designed and routed with fk. `out/*.fkp` are the results.

## What worked
- Drawing stations once (`tf/line.py`) and stamping them every 32 tiles.
- fk's router for every factory block: seconds, no findings.
- The spidertron for everything out of roboport reach.
- A logistic condition on output hands as the stock limit in the parts pods.

## What failed, and the fix
- Fuel interrupt pointed at a smelter: deadlock. It points at the coal mine now.
- The coal train sat at smelter platforms when they were full: its stops have a 40 s limit.
- Hands left holding an item after a recipe change block the machine: `unstick()` rebuilds them.
- Poles landing in separate networks after a build: `tf/nets.py` shows what is dark.
- Wide removal boxes took things I wanted: keep them tight.

## Log (played, game minutes)
- 106 railway; 121 signals; 188 first trains; ~300 copper line; ~328 red-green works and 20 labs built, not yet shown producing.
- 335: plastics and sulfur researched, 3 pumpjacks running, oil works mostly built with no stations yet. No losses to enemies, no defences.
