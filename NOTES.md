# Run 17: deathworld

**The brief**: "Run 17, deathworld." Read as the game's own death-world preset, Space Age on, the toolkit's kit.

**The map**: seed 1587552559 with `map-gen.json` (death-world preset). `python start.py FOLDER` makes it and saves `bare` and `start`.
Then `fk sim play challenge/p1_open.plan --folder .game/main`, and each later plan from the save named on its first line.

**Changes to the start**: (1) death-world map settings (`kickoff-deathworld.lua`); (2) whatever dies leaves a ghost
(`lua/ghosts.lua`), which the game gives with construction robotics; the kit gives the robots but not that. Nothing else is given.

## What a real game did (from ghosts, on the base's own goods; no items by script)
See the bottom of this file for the latest state.

## What we know about the biters here
- A dozen spawners stand at x -78..-50, y 104..127, 30 cells from the iron field (x -37..-2, y 65..89). Others: west (-200,30 and -215,-55), south-east (165,110).
- The first raid (35 to 45) comes between minute 16 and 18, then one of about 115 at 23, then 60 to 100 every 3 to 5 minutes, from the
  south-west mostly, the west (over the copper and the water pipes) and the south-east (the coal).
- **Turrets standing within about 35 cells of the nest set the raid off early**; beside the mine's north side (-20,63) they do not.
- Four turrets with 5 magazines each beat the first raid, eight beat the second with nothing lost. Without them the base is gone in three minutes.
- **Small biters cannot hurt the kit's spidertron** (15 flat armour). Parked at (-30,62) it holds a crowd round itself while the turrets shoot. Worms hurt it: 12 a second among the nests.
- A strike with 16 turrets and 200 magazines at minute 31 failed: 1600 kills, one spawner, base lost. It needs far more, close enough to reach the spawners (18 cells).

## What works for building
- 50 logistic robots with one item each carry about 130 items a minute. Hauling iron plates by robot stalled everything; **shops on the
  plate belt** (`s_guns`, `s_drill`, `s_circ`, `arm1`) doubled the growth.
- A hand (inserter) that stands when its machine changes work may hold what the new recipe never wants: take it out (`decon`) and set it again.
- The spider's robots pocket whatever is taken down near it: it leaves the yard in the first second.
- Limits on every shop's last hand (stock below N) decide what grows; guns and rounds unlimited ate all the iron.

## State (real game, from ghosts, on the base's own goods)
- 0:23 the first great wave (115) dies with nothing lost. 0:38 copper on its belt. 0:44 red science, 0:57 green.
- 0:58:40 to 1:02:50 **the strike: the whole south-west cluster (12 spawners, 2 worms) destroyed.** The spider walks to (-44,86) with 400
  rounds and 20 turrets aboard, 24 turret ghosts at (-50,92), then 14 at (-60,102), then 14 at (-66,113); afterwards the turrets behind go back to store.
  Before it: gun damage 1, firing speed 1, 5 makers of rounds, 350 rounds in stock.
- 1:12 iron 450, copper 312, rounds 90 a minute, 72 turrets, 2800 kills, 62 pieces lost since the start.
