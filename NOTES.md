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

## State (real game, from ghosts, on the base's own goods; every number read from the plays)
| game time | plan, from save | what stood |
|---|---|---|
| 0:23 | `p1_open` (start) | the first great wave (115) dies, nothing lost |
| 0:44 / 0:57 | `p1_open`, `p2_science` (copper2) | red / green science |
| 1:03 | `p2_science` | the south-west cluster (12 spawners, 2 worms) destroyed by spider and turret creep |
| 1:45 | `p3_steel` (h112) | steel, a belt-fed science block with 12 labs, a full ring of guards; 620 iron a minute |
| 2:02 | `p4_blue` (h145) | second iron works (15 drills, 12 steel furnaces): 1000 iron a minute; 24 labs on two pack belts |
| 2:19 | `p4_blue` | the routed oil and blue works laid when sulfur is known; first blue packs about 2:33 |
| 2:41 | `p4_blue` | flamethrowers known; military packs flow |
| 3:15 | `p5_fire` (h245) | a ring main of crude to flame turrets, 24 labs busy for the whole half hour, robotics known |
| 4:00 | `p6_silo` (h315) | advanced oil with cracking, coal on a belt to the plastic plant, 14 flame turrets, 74 logistic robots; low density structure known; nothing standing in ruins |
| 5:00 | `p7_rocket` (h400) | 17 flame turrets on one ring main: no guard lost for an hour; processing units, rocket fuel, concrete known; silo science begun |
| 6:00 | `p7_rocket`, an earlier version without the west field | 280 processing units and 1100 concrete in store, silo science 22%; the home iron field runs out (45k left, 400 plates a minute and falling) |

**Only drawn, not yet played to the end**: the silo itself (`out/silo.fkp`), foundations and starter pack (end of `p7_rocket`).

### How the plans chain
`p1_open` > `p2_science` > `p3_steel` > `p4_blue` > `p5_fire` > `p6_silo`. Each begins with `from SAVE`. Two drawings read what stands from the
save before them: `lua/occ.lua` writes `occ-SAVE.txt`, then `python ring.py h245` draws the fire ring and `python silo.py h315 45,-21,52,-16` the silo works.
All other drawings: `python make_*.py`.

West field: `lua/occ.lua` at h400, then `python west.py h400` (roboports, trunk belt, drills, crude line with flame turrets).

### Learned after 3:15
- **What holds a death world is crude oil**: 17 flame turrets on a ring main killed a third of everything after 4:00 and the losses of guns went to none.
  They stood late in the first tries because a storage chest, an engine tap and a turret shop's hand were missing: look at the shops first when ghosts stay.
- Piercing rounds matter too: the same base without them lost 100 guns in an hour. But they eat a steel each two rounds: count them in the steel.
- Kill nothing that plays: a helper's 300-second limit cut a long play and spoiled the save it had started from (made again from the save before, to the same tick and numbers).
- The home iron (270k) is gone after six and a half hours at 900 a minute. The next field lies at (-160..-142,72..87), 360k.

### Learned after 1:45
- **A wave breaks a base whose robots are busy.** With 500 ghosts laid at once the guards got neither rounds nor repairs and a wave of 160 went
  through from the east at 2:53. So: guards first, iron second, big works last, and each big work only when the one before stands.
- Doubling iron before oil brought blue science 14 minutes earlier than oil first.
- When the shop turns every small assembler into a bigger one, drawings that ask for small ones wait for ever.
- Swapping rounds in turrets by robots must count what is already ordered, or turrets stand empty waiting for rounds that do not exist.
- A pumpjack must run before oil processing can be researched (the game's own trigger).
- 3 wells at 95% give about 28 crude a second: basic processing carries about 20 blue packs a minute, advanced with cracking twice that.
- The robots build only within 55 cells of a port: anything drawn outside waits for ever.
