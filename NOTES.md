# Run 28, Vulcanus start

Base on Vulcanus from the first second, spidertron in the kit, no player character. `start.sh FOLDER` makes the start, `site.py` draws every
layout into `out/`, the plans `p1`, `p2`, ... are played in order, each from the save the one before it made.

## The start (what was changed, and why)
The library kit on Vulcanus is stuck: no water, no crude oil, no iron ore. `lua/kit.lua` is the library's kit with these changes:
- set up on `vulcanus` at -12,-24 (a plain with coal south, a lava pool north, acid geysers east). `world.json` is told `vulcanus` after the start.
- out: reactor, fuel cells, heat exchangers, heat pipes (no water to boil), the three oil wells. In: 14 solar panels, **four foundries**
  (a foundry needs lubricant and refined concrete, which need blue science: one melter and one caster for each metal breaks the circle).
- known from the start: `planet-discovery-vulcanus` (its triggers are rocks and calcite) and `oil-processing` (its trigger is crude oil, which is not here).
- 75 blue packs, the price of advanced oil processing: petroleum gas on Vulcanus comes only from cracked heavy oil, and blue science needs plastic.
- Turbines stay: acid and calcite make 500 degree steam. The spidertron and its ten robots stay as they were.

## Rules kept
All pastes are ghosts built by robots from stock; packs are paid in labs; rocks are ordered out as a deconstruction planner would.
`.game/look` is a second copy of the map with its rocks removed, used only to ask what the ground takes (`can.py`). Nothing from it enters the run.

## What a real game did (main game, `.game/main`; game hours)
| at | |
|---|---|
| 0h24 | `p1`: ore out of volcanic rocks, furnaces, benches, four labs on red packs |
| 2h23 | `p2`: roboports hop from rock field to rock field, seven spider tours; green packs, electric drills on calcite; research to oil gathering |
| 2h28 | `p3`: acid wells, 500 degree steam, carbon and tungsten carbide (which unlocks foundries) |
| 2h31 | the kit's four foundries stand on the lava. 4,400 iron plates in the 2.5 hours before, 5,000 in the 40 minutes after |
| 4h06 | save `p3`: benches again with lava's limits |

| ~27 h | `p4`-`p7`: oil from coal, blue packs, silo; **first launch**, platform `spark` |
| ~43 h | the second station (the first and one before it were shot to pieces for want of rounds): white packs land at the pad |
| ~49-53 h | logistic system, thruster |
| ~57-59 h | military, production and utility packs from benches of their own; 28 labs, 16 of them taking all kinds out of chests |
| ~60 h | station two dies: plastic, coal and acid had run out below it. About 1,600 white packs in its life |
| 62-69 h | gun damage 4, firing speed 4; demolisher 4 killed at 63 h (save `free4`), demolisher 3 at 69.4 h with 27 guns lost (save `free3`): the tungsten field north is ours |
| 75 h | the tungsten road (288 belts) runs: plates, carbide and **metallurgic packs**; damage 5, speed 5 (save `metal`) |
| 76.8 h | **station three** complete in one game hour (save `station3`); it nearly died three times (see below) and has given over 3,500 white packs since |
| 84.5 h | Fulgora known (save `fulg` at 89 h); by 92 h also Gleba, asteroid reprocessing, cliff explosives, robot speed 4, damage 6 |
| ~99 h | the ship `skip` stands whole in orbit, 12 guns, built rocket by rocket |
| 99-102 h | **blackout**: the new oil block drank the acid the turbines burn, then the calcite ran out. The ship above ran out of rounds and was lost with its hub at ~105 h |
| 102-110 h | black start (calcite off a belt), seven more acid wells, 32 steam engines, two new calcite rows, ten big drills on coal; blue, green, red, engine and production benches fed by robots |
| 111-117 h | the second ship, `skip2`: starter pack to finished ship in ~5 game hours, 30-odd rockets |
| **118.5 h** | **Nauvis reached**, hull whole, twelve guns (save `nauvis`) |
| **119.3 h** | **Fulgora reached**, hull whole, twelve guns (save `fulgora`, taken as it turned for home) |
| 119.6 h | on the way back to Nauvis the rounds ran out and the ship was destroyed |
| 120-127 h | lab, blue, red, green, module blocks; then a **second blackout** at 127 h: calcite at nothing in the store, coal and calcite fields nearly dug out |
| 128-130 h | black start on two solar arrays' worth of light and calcite off belts; **true coal liquefaction** (no calcite, twice the gas a coal) in the eastern oil block; last cores of both fields under big drills |
| 131-137 h | speed modules in melters, casters, circuits, refineries; 24 more steam engines; four fresh acid wells |
| 137.5 h | **a solar field of 528 panels** (126 MW at noon) out of surplus circuits, laid in under one game hour |
| 139.8 h | 100 guns at the border kill **demolisher number three** (30,000 health; three guns lost). The north-east is free (save `free8`) |
| 141 h | **the east mine**: coal and calcite side by side at 213..280,-275..-240, 321 belts home with a lane of each, 169 more to the refineries |
| 143 h | sixteen labs at work without a break on packs of seven kinds, 1,800 of each an hour |
| 146-150 h | night brownout (the old calcite road was dry: `splice` sends the new calcite over to it); **second coal road**, 556 belts |
| 151 h | its last missing belt, half a tile outside every port, joined by `eport6`; coal from nothing to 9,000 in store |
| 152.9 h | `p11` reached its written end and saved; `p12` runs on from that save |
| 155 h | a brownout of my own making: a chest's request list rewritten without the calcite a steam plant ate from it |
| 156-160 h | idle foundries tapped for the robots (`irontap`, `cabletap`), four plastic plants, bricks: red circuits 6,000 to 9,300 an hour |
| 161.6 h | **the great coal field**, 3.9 million, at 254..283,-430..-400: eight big drills, 153 belts into the head of the second road, then four more drills for the first road's empty lane |
| 164 h | the station gave no white for hours: its hold was full of plate. Two hand settings (`lua/hold.lua`) and carbon by rocket: 900 an hour again |
| 167.5 h | **second oil block**, three refineries with a steam plant of its own |
| 170-173 h | **second acid field**, eleven geysers of 300-380 % round 300,-10, a main of 180 cells: acid from 210 to over 400 a second. Every pack went up at once |
| 174-176 h | 38 more engines (seven stood on the coal road and cut it for half an hour; see below); 802 carriers |
| 177.5 h | 888 carriers and none free: 360 of them stood in line to charge. **Fourteen more ports in the core** and 600 were free within the hour |
| 178.5 h | four more processing-unit makers in a ring of acid; steel casters at speed |
| 180 h | **third iron works** at the lava's edge (one melter, two casters): 81,000 to 103,000 plates an hour |
| 181-182 h | 54 more engines on three steam plants: 190 MW without the sun |
| 183-184 h | two more red-circuit benches; surplus stone carried to the lava, so that the copper melter runs |
| **184.6 h** | per hour: 2,660 red, green and blue packs, 2,000 production, 1,000 utility and military, 900 metallurgic, 900 white; 155 technologies. At 150 h it was 1,360 of the basic ones |
| 186 h | one more green-circuit bench (`circ4`) and six hands on the east cable foundry (`cabletap3`), because cable stood at nothing in store with 6,000 iron plates beside it. **No gain seen yet**: over the 0.37 h after it, 58,000 green circuits and 230,000 cable an hour, against 61,000 and 233,000 before; three of the four new machines were short of ingredients when looked at |
| 187.5 h | a fourth cable foundry (`cable4`) on the west end of the copper melter's pipe: cable went from nothing to its stock limit (9,000), green circuits too (4,000). In the first 0.29 h: 77,000 green circuits and 284,000 cable an hour; less since, because the stores are full |
| 189 h | **36 more engines** (`eng6th`; the last four stood outside every port's reach until `eport9`) on the west steam: at full dark the old plant ran at its ceiling of 190.5 MW and a machine's buffer fell to 0.45. Now 188 MW at full dark with every buffer full, 223 MW of steam in place |
| 190 h | `mods7` was pasted and half taken back: productivity modules cut the three `oil4` refineries from speed 1.60 to 0.85 while gas, not coal, was short. They have speed modules again (`fast25`); the plastic plants keep productivity. Plastic 31,700, red circuits 14,000 an hour (0.2 h window) |
| 191.3 h | fast inserters on the coal of the three `oil4` refineries (`out/oilhands.fkp`, a small layer by hand, pasted over `oil4`): one refinery stood empty between swings of its plain one. All six run without a wait now, yet plastic is the same, 31,800 an hour (0.3 h window). Coal in store fell from 9,000 to 4,500 since the refineries run at speed: watch it |
| **190 h** | **metallurgic packs have stopped: 0 an hour, no tungsten ore left in store**. The last ore ran out between 188 and 189.7 h |

### Where it stands at the end (counts of 184.6 h; the rows above are newer; last save `h192`, 192 h; no ghosts left)
Counted over all labs since the start (the game's own statistics, packs used): red 123,000, green 123,000, blue 116,000, production 58,000, utility 50,000, military 52,000, white 53,000, metallurgic 62,000.
Coal 80,000 an hour (two yellow roads, full), plastic 28,500, red circuits 12,600, green 61,000, cable 233,000, iron 103,000, steel 16,000. 932 carriers, 46 ports, 191 MW of steam and 524 panels.
Reached with ships: Nauvis and Fulgora (no landing). Not done: Gleba, a ship that comes home, a settled second planet.

### What comes next
1. **Tungsten ore is out**: the northern field is dug to 20,000 tiles' worth, two drills still find some. The next is 1.27 million at 448..512,-576..-544, 330 cells beyond the great coal field (seen only on the scratch copy; whose ground it is was not asked). Metallurgic packs stand at nothing since 189 h: this is the first thing to do.
2. Coal: both roads are full. Fast belts on the second (556 + 153 cells), or a third road; the field gives far more than they carry.
3. Low density structure and rocket fuel hold the rockets: one hull foundry, three fuel benches.
4. Gas for plastic: two to four of seven plastic plants wait for it at any look, and all six refineries run without a wait. More refineries come before more red-circuit benches (4 refineries, 28 speed modules in store), but coal in store is falling, so a third coal road may have to come first.
5. Low density structure stood at nothing in store.
6. A ship with a furnace aboard and 1,000 rounds for the way back; then Gleba.

## Played by hand between the plans
`p11` only keeps the game running and the labs busy; since save `free4` the base is changed live while it plays. To build it again: `python site.py; python station.py; python skip.py; python engines.py; python mods.py`,
then paste in this order what stands: ... `battery("battle4")` and `battle3` (guns; taken up after the kill), `tungports`, `tungroad`, `tungmine`, `tung`, `tungpipe`, `waste`, `yard`, `yard2`, `calc3`, `caltap`, `plas`, `advs`, `qchip2`, `circ2`, `modo1`, `modo2`, `mods1`-`mods3`, `oil3`, `acid3`, `eng` (then `python island.py`, which keeps the well pumps on a net of their own), `calc4`, `calc5`, `coal4`, `coal5`, `blu2`, `eng2`, `blu3`, `prod2`, `grn2`, `red2`, `chunks`, `cable`, `iron2`, `coal6`, `coal6p`, `coal7`, `calc6`, `lightlink`, `advs3`, `advs4`, `link4`, `blu4`, `fr2`, `mod2`, `stonehands`, `acid4`, `eng2nd` (`island.py` again), `steel2`, `steelport`, `sun`, `solar.py` + `sun1`, `sun2`, `eport0`, `eports`, `battle8`, `eports2`, `emine`, `eroad`, `estation`, `eroad2`, `estation2`; modules: `python mods.py`, `mods4`, `mods5`, `fast1`-`fast10`.
`skip2.sh FOLDER NAME` builds the ship from nothing; `parked.fkp` lets its hands touch only plain rounds, `underway.fkp` piercing ones too.
`swap.sh OLDDIR LAYER` takes up what a redrawn layer no longer has and pastes the new one. `engines.py` names every bench turned over to something else for a while, with the `recipe` line it needs.
Rockets by hand: `station.sh`, `station2.sh`, `feed.sh` (supplies), `skip.sh` (the ship). After any paste of `pad.fkp`: `fk request @-68,16 cargo-landing-pad space-science-pack=9000`.
Since 150 h, in this order: `eroad3` (path kept in `eroad3.txt`), `estation3`, `splice`, `eport5`, `eport6`, `plast2`, `irontap`, `cabletap`, `redtap`, `brick3`, `brick4`, `eport7`, `eport8`, `emine3`, `emine4`, `oil4` (with `oilport`, `oil4calc`, `oil4heavy`), `circ3`, `eng3`, `eng4`, `cabletap2`, `pipe2`, `acid5`, `tung2`, `aport1`-`aport3`, `acid6`, `acid6b`, `carb2`, `advs5`, `eng3rd`, `twopoles`, `robo2`, `robo3`, `charge`, `qchip3`, `iron3`, `eng4th`, `eng5th`, `advs6`, `advs7`, `link7`, `stonesink`, `circ4`, `cabletap3`, `cable4`, `eng6th`, `eport9`, `oilhands`; `fast14`-`fast38`, then `mods7` and after it `fast25` once more (`python mods.py`). After poles near the wells always `python island.py`.
`out/` is what stands. `site.py` run again draws `acid6`, `aport1`, `aport2`, `eport5`, `eng3rd`, `eng4th`, `eng5th`, `advs6` and `advs7` a little differently, because ground data were added after they were built: `git checkout` those nine before pasting.
Small bench turnovers (recipe by hand): -14,-5 steel chest, -17,-2 provider chest, 4,15 fast inserter, -5,18 pump, 1,18 roboport, -41,-2 speed module, -25,8 logistic robot, -58,-40 copper cable.
The great coal field was found on the scratch copy of the map; nineteen chunks north-east of the real map were made by script for scouting at ~140 h, the rest by the spidertron walking there. No items were made by script.

**Saves gone back to**: `arms` twice (battery 4 was lost with its guns on the animal's ground, then once with guns unloaded; the third try stood). Everything else ran forward.

## What went wrong, what tends to work
- **Iron before the foundries is the whole start.** Every early stop was iron: 294 inserters for green packs ate more than all the buildings.
- A spider on a nine-stop tour fills its trunk with stone by the fourth stop, and its robots drop the rest: 1,560 iron ore lay on the ground.
  Two to four stops a trip, then home to unload (`tour.py`, trips g to l).
- The spider's autopilot stops for good at a lava shore. Walk each stop first on the rock-free copy.
- Do not take the ore furnaces down before the foundries cast: p3 once stood with 600 ore and nothing to melt it.
- A block of `on ... repeat` rules never ends, so what follows its `( )` never runs: save and stop belong in the building track.
- A hand keeps what the last recipe left in it: take it up, change the recipe, lay it again.

- **Stone comes only with molten metal.** Full iron and copper stores melt nothing, so bricks, walls and military packs stopped with 1,500 plates in store. Surplus steel now rides into the lava on the stone belt (`waste`), only while stone is short.
- **A hold without a free slot is a dead station.** Asteroid chunks take a slot each: fifty of them, and rockets could not unload, nor any hand put back. Hands now stop at eight chunks. The landing pad can ask for what the ground does not hold (ore, ice, chunks): pods bring it down and free the slots.
- A loader that waits for an item the store has not got stands still while the station starves: `ship.sh` now launches when the load stops growing.
- Calcite is what the whole base hangs on (melters, refineries, steam). A tap that filled a chest with 4,800 starved the refineries of it; taps stop at 400 now.
- Nothing goes under lava: a belt pair across it stands and does not join, and nothing says so.
- A feed from the side fills one lane. Two dead belt stubs halved the coal of the base for thirty hours; taking them up made the corner a curve.
- A deck laid rocket by rocket is shot away before its guns have a floor. Fill the bare hub's hold first (it stands an hour), then lay everything at once.
- Script files that are running must not be edited: bash reads them as it goes.
- **Neutralisation gives 1,000 steam for a calcite, not ten thousand**: a turbine burns 216 calcite an hour, an engine 108 for a sixth of the power. The steam plants, not the melters, dug the field out. Vulcanus sun is four times Nauvis's: panels first, steam for the night.
- Simple liquefaction eats two calcite a batch: seven refineries, 10,000 an hour. The true one needs heavy oil to start (the old block's was there) and never asked for more.
- A speed module gives 20 % for 50 % more power. In the one machine a whole chain waits on it is the cheapest building there is; paste over productivity modules swaps them.
- A melter at 180 % makes ten stones a second; one hand takes five, and the melter then says `full_output` with no metal in it.
- A chest half a tile outside the logistic square held 4,800 steel while the base had none.
- Two benches given the same place by a changed script order overwrote each other. New blocks go to the end of `site.py`.
- When no carrier is free, look at how far they fly: coal from a station 140 tiles off took them all.
- **A ship in orbit over Vulcanus eats ~300 magazines an hour doing nothing** (652 tiles draw a lot of rock). Over Nauvis it eats none. Load, go, and do the waiting there.
  Rounds used: Vulcanus to Nauvis ~170, Nauvis to Fulgora ~200, over Fulgora ~100 an hour. A round trip wants 1,000 rounds, or a furnace aboard: it came home with 450 iron ore and nothing to melt it.
- A rocket carries 50 piercing magazines, or iron for 225 plain ones. The press aboard needs plates: ore from the crusher is no use without a furnace.
- The landing pad fills with chunks as well (52 of 80 slots), and then white packs stop coming down. A chest that asks for chunks and a hand onto the stone belt sends them into the lava.
- New oil works need their acid and calcite counted first: seven refineries with 2,000 steam/s of turbines on the same wells put the lights out for three hours.
- Finished logistic robots do nothing in a chest: 42 of them lay there while not one of 184 was free.
- **No free carrier can mean no free socket.** Look at `to_charge_robot_count` before building robots: more of them only made the line longer.
- A foundry does not take the carbide recipe (the game says nothing, it stays without one).
- A melter that says `full_output` with stone in it wants a way out for stone, not a buyer for metal.
- **Cracking water was the biggest eater of acid**: a condenser turns 1,000 steam into 90 water. Eight crackers took more steam than all turbines. When everything is a little short, look at what the shortest thing is made of: acid stood behind steam, water, gas, plastic, circuits and packs.
- A layer whose path is searched anew after the ground data changed no longer lies where the real belt lies. Pin the path of what is built, or the next layer is pasted on top of it.
- Well outlets: facing N at x+1,y-2; S x-1,y+2; W x-2,y-1; E x+2,y+1.
- A request list set by hand replaces the whole list. Read it first.
- A line begun beside the buried end of a pipe does not join it.
- True liquefaction needs a first 25 heavy oil a refinery, and the crackers of a joined block drink it all: take up the pipe to each heavy cracker for a few minutes, then lay it back.
- After a block is fixed, look for the next one along the same chain: calcite, then coal, then a missing belt tile, then cable, then iron, each hid behind the one before.
- The first coal field (about 900,000) and the first calcite field (500,000) lasted 140 hours; big drills use up half of what they dig. Productivity modules in refineries, crackers, plastic, silo and hull foundry stretch it.

## Benches (free parts, another game, nothing of it enters the run)
- `bench_station.py`: the station over Vulcanus, 80 minutes at a time. What it taught:
  - Medium asteroids come to a station that stands still. Unarmed it is gone within the hour; a bare hub loses 650 of 5,000 health in 30 minutes.
  - A hub never lays a tile that would close a ring round empty space: the floor must be solid (`out/station_floor.lua`).
  - A medium asteroid costs about six yellow magazines after two damage upgrades; the station eats 52 iron plates a minute: a rocket of iron each 20 minutes.
  - Hands that take from the hold must name what they take. One whose machine is shot away throws the hold overboard.
  - Lost machines leave ghosts only once construction robotics is known. With spares and repair packs aboard it mends itself: 300 white packs in 50 minutes, nothing lost for good.
- `bench_guns.py`, `bench_mines.py`: mines do nothing to a small demolisher (30,000 health, heals 2,400 a second); a hundred guns with piercing rounds at damage 4 and speed 4 kill it in 6.5 seconds. Forty lose.
- `bench_skip.py`: the ship of `skip.py`, all parts given. With plain rounds it was torn apart half way to Nauvis at 90 km/s. With piercing rounds it reached Nauvis and then **Fulgora** (30,000 km; there is no lane from Vulcanus) with twelve guns of twelve, about 760 rounds from first tile to arrival.
  What is put in the hub's drop slots there lands in a container near 0,0 and stays in it: with no person on the ground nobody can stand a spidertron or a port up. Fulgora can be reached from here and supplied, not settled.
- The bench map, with chunks made by script, was also asked where the next ores are (coal, calcite, tungsten within 450 tiles). The real game has not seen them.
