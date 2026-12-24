# Run 15, recursive blueprints

Started 2026-12-24 19:57 UTC, job of under six hours.

## The idea in one line
Every cell holds the whole genome (a blueprint book) and a tiny circuit; when what it eats piles up at the tip and what it makes does not, it lays a copy of itself ahead.

## The rule set
The game itself has nothing that lays a blueprint without a player. `mod/recursive-seed` (own work, no code of the known mod) adds two entities,
a **blueprint deployer** and an **area scanner**, and one technology (50 red packs). Rules at the top of its `control.lua`. A blueprint cannot hold itself,
so an empty deployer copies its book from another one on the same wire: the red wire hands the genome down.

## Really ran (bench, free goods)
- 20:04 miner row: from one cell of 4 drills to 5 cells over the near iron patch in 2 game minutes; it stopped by itself at the edge of the ore.
- 20:15 smelter line: from 6 furnaces to 42 in 10 game minutes, one cell each time ore and coal piled up at the tip; stopped by the roboport's 55 cells.

## What comes next
Science and lab organs, a mall that makes what is short, then the real run from the kit.
