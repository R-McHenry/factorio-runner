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
| 5:00 | `p7_rocket` (h400) | the spider has cleared the west; the west iron field stands (20 drills, two roboports, 4 flame turrets, 40 guns); 40 builders and 30 carriers more; nothing in ruins |
| 5:30 | `p7_rocket` | half an hour without one loss; 161 processing units, silo science 26% |
| 6:00 | `p8_silo` (h530) | second copper rows, stone again: 1033 concrete, 227 processing units, silo science 42% |
| 7:00 | `p8_silo` | silo science 96%; 74 spawners and 59 worms killed in all, the whole west, north and home side free of nests |
| 7:03 / 7:48 | `p9_rocket` (h700) | rocket silo known / the silo stands |
| 8:19 | `p10_orbit` (h800) | **the first rocket flies; the platform Firstlight stands** |
| 9:15 | `p10_orbit` | the space station works after three launches: one collector, two crushers, one pack maker, three panels |
| 9:39 / 9:58 | `p11_space` (h930) | landing pad stands / the first space packs, made in orbit, are in the labs |
| 12:00 | `p12_beyond` (h1000) | 310 space packs, five launches; physical damage 4 and refined flammables 2 known; 258 turrets, nothing in ruins |
| 12:30 | first try of `p13_ship` | **the whole base dark**: the reactor full of spent cells. Played again from 12:00 with a hand that takes them out |
| 14:00 | `p13_ship` (h1200) | the second pack maker and the ship's floor (268) stand; about 1,600 space packs an hour |
| 16:10 | `p16_copper` (h1600) | **space-platform-thruster known; the thruster made at 16:11 and mounted, its fuel full at 16:26**; new copper corner: 88 to 215 ore a minute |
@@REST2@@

@@DRAWN2@@

### How the plans chain
`p1_open` > `p2_science` > `p3_steel` > `p4_blue` > `p5_fire` > `p6_silo` > `p7_rocket` > `p8_silo` > `p9_rocket` > `p10_orbit` > `p11_space` > `p12_beyond` > `p13_ship`. Each begins with `from SAVE`. Two drawings read what stands from the
save before them: `lua/occ.lua` writes `occ-SAVE.txt`, then `python ring.py h245` draws the fire ring and `python silo.py h315 45,-21,52,-16` the silo works.
All other drawings: `python make_*.py`.

West field: `lua/occ.lua` at h400, then `python west.py h400` (roboports, trunk belt, drills, crude line with flame turrets).

### Learned after 3:15
- **What holds a death world is crude oil**: 17 flame turrets on a ring main killed a third of everything after 4:00 and the losses of guns went to none.
  They stood late in the first tries because a storage chest, an engine tap and a turret shop's hand were missing: look at the shops first when ghosts stay.
- Piercing rounds matter too: the same base without them lost 100 guns in an hour. But they eat a steel each two rounds: count them in the steel.
- Kill nothing that plays: a helper's 300-second limit cut a long play and spoiled the save it had started from (made again from the save before, to the same tick and numbers).
- The home iron (270k) is gone after six and a half hours at 900 a minute. The next field lies at (-160..-142,72..87), 360k.

### Learned after 4:00: the spider's hunt (`lua/hunt.lua`)
- **Hit and run clears nests.** Standing and shooting, the spider died among 60 small spitters with its rockets spent on them. Now it shoots from 33 cells, and when
  25 enemies are near it walks home and the swarm dies on the home guns and flames; it mends (repair packs in its trunk, its own robots) and loads, and goes again. Its
  rockets are off at home. 170 rockets took the first six spawners; 2,300 rockets the 74 of two hours, without the spider falling below 1,300 of 3,000.
- It needs: rockets (one small shop makes 5 a minute), 40 repair packs in the trunk, and a resting place **inside** a roboport's 25 cells, or it never loads.
- After the first hour of it the guards at home lost nothing any more, and an outpost 140 cells away stood where three tries had failed.
- **Robots were the real brake at 4:30**: none free of 30 builders and 50 carriers, though every shop had goods. Forty more of each and the works moved.
- A new port far out draws robots from home; if the port between dies, they are cut off there. Guard the middle port first.
- Ghosts of turrets, belts and drills far out were all built in four minutes once the nests were gone.

### Learned after 14:00: one jam after another (each hid the next)
- **Light oil shut the refineries.** The crackers were taken out when rocket fuel was short; when its stock was full nothing drank light oil, so no gas, no plastic, no red circuits, no blue
  packs. Fixed by the crackers in their old places (`lua/crack.lua`): plastic 0 to 1,800 in fifty minutes.
- **The landing pad kept 3,200 packs.** My script failed on the pad's order section and the packs went no further; an error in an `on` rule is only a line in the record. Read those lines.
- **Copper ran out at about 15:00**: two drills of ten had ore. The spent drills went to the last thick corner (`lua/cu3.lua`), and the piercing round shop, which ate four fifths of the copper, stopped.
- What to look at first when a study stands still: which pack the labs lack (`lua/study.lua`), then follow that pack's machines back (`lua/mach.lua`), not the study.

### Learned after 9:00
- **A reactor stops for good when 50 spent cells lie in it.** It came 12 and a half hours in: every machine, lab and laser of the base dark at once, seen only as "no power". A hand
  that takes the spent cells out belongs beside the hand that brings fresh ones (`lua/spent.lua`). Gating the fresh cells by heat over a wire was tried and failed: the hand
  heard 504 degrees, wanted less than 560, and never woke. No gate is needed: the hand brings a cell by itself once the reactor is cool, 50 cells in 12 hours.
- **A platform's hold fills with what nobody uses.** 1,900 carbon took 38 of the 59 slots, and the silo sends a mixed load only when every good fits: the rocket waited for hours. Now hands
  throw carbon above 400 and ice above 700 overboard, and the crushers' hands stop there too (`lua/dump.lua`).
- The silo flies a load as soon as it has one: ask for iron in loads of 300 (`load=300`), or a rocket goes up with ten plates.
- The labs share belt lanes between packs. Military packs with no study that uses them shut the blue ones' lane: 18 labs of 24 stood without blue. Stop their hand and study a military thing first.
- After ten hours big biters come home with the spider and kill it (twice). It stays at home now.
- A splitter fed from its side stands still without a word: the north row of the west field lay blocked for two hours.

### Learned after 5:30
- A shop's goods stop for one missing thing: the concrete for a chest under the stone drill, the oil for one rule left out of the next plan (`conv.lua`).
- Robots can put one stack of each good straight into a machine (`lua/fill.lua`); past that its hands do it, 50 a minute for a plain one.
- All that lies at the end of the plate belt starves first (engines at the blue works), while shops at its head are full.

### Learned after 1:45
- **A wave breaks a base whose robots are busy.** With 500 ghosts laid at once the guards got neither rounds nor repairs and a wave of 160 went
  through from the east at 2:53. So: guards first, iron second, big works last, and each big work only when the one before stands.
- Doubling iron before oil brought blue science 14 minutes earlier than oil first.
- When the shop turns every small assembler into a bigger one, drawings that ask for small ones wait for ever.
- Swapping rounds in turrets by robots must count what is already ordered, or turrets stand empty waiting for rounds that do not exist.
- A pumpjack must run before oil processing can be researched (the game's own trigger).
- 3 wells at 95% give about 28 crude a second: basic processing carries about 20 blue packs a minute, advanced with cracking twice that.
- The robots build only within 55 cells of a port: anything drawn outside waits for ever.
