# Run 01: minimal buildings

One of each building, each assembler and furnace tier counting separately. Belts, inserters, pipes, poles, chests, combinators unlimited.
Recipes are switched by circuit from the network's stock. Standard map and kit (`fk sim start --kickoff --folder .game/main`), Space Age on.

## How it works
- `lib/fac.py` drives a game (time only moves inside `run`/`until`) and pastes blueprints as ghosts; `lib/base.py` holds positions and hand moves; `lib/brain.py` builds the control blocks; `lib/st.py GAME` shows a game.
- **Control block** (one per machine, west of its row): a column per recipe, best first. Stage 1: stock < target and parts in stock -> `signal-P = 2^k`.
  A clocked latch holds P for 40 s. Stage 2: the highest bit of P picks the recipe (x 1,000,000) and its parts (x a batch). Two filters send the recipe to the machine and the parts to its request chest.
- The request chest throws out what is no longer asked for; what a machine holds at a switch leaves by the out hand. 40 random switches on a bench: nothing stuck.
- Furnace: the hand's filter follows the choice; a half-fed run (steel 5, brick 2) is fed up before the ore changes.

## Buildings standing (limit one each)
reactor, heat exchanger, steam turbine, offshore pump, roboport, spidertron, assembler 1, stone furnace, lab, burner drill (coal).
**Raised:** electric drills 1 -> 2 at 3h02: the kit's copper ore was gone and copper plates were asked for (real stall); one on iron, one on copper.
Added at one each: assembler 2, steel furnace (9h), pumpjack, refinery, chemical plant (14h), storage tank (28h).
**Raised:** electric drills 2 -> 3 at 24h40: the iron drill's ground was mined out, iron plates at 0 (real stall); two on iron, one on copper.
**Raised:** pumps to 11 between 27h and 29h12. The stall was seen on the bench first, not waited for in the real run: with one plant and one assembler 2, the refinery jams on whichever oil is not used, and a second fluid cannot reach a port that holds the first. Three valves and a one-way door at the plant, four and a door at assembler 2, two at the plant's outlets.
From the kit, standing at the start: six solar panels, two accumulators (to come down to one each).

### Standing at 331h21 (the end of this run), per surface
| Surface | One each of | More than one (raised after a stall, dates in the log) |
|---|---|---|
| Vulcanus (alive) | foundry, assemblers 1, 2, 3, chemical plant, refinery, stone furnace, lab, roboport, rocket silo, beacon, steam turbine, offshore pump, pumpjack, big mining drill, spidertron (the only one of the run) | 2 electric drills (calcite), 13 solar panels at the base and 6 at the mines |
| Nauvis (stands still since about 230h: no copper ore, no spidertron) | assemblers 1, 2, 3, stone, steel and electric furnace, plant, refinery, lab, roboport, silo | 15 to 17 electric drills, 2 pumpjacks, 50 solar panels, 6 boilers and steam turbines |
| Orbit over Nauvis | assembler 1, crusher, collector | 4 solar panels |

Science made in the real game: red, green, blue, purple, military, space, metallurgic, yellow. On Vulcanus alone, out of lava, coal, calcite and acid: red, green, blue, purple, yellow (299h on, one list, no swapping).

### What comes next
The saves are not in this repository (`.game/main` is lost with its machine): the scripts in the order under Rebuild are the way back.
1. Let step 81 run (`python challenge/81_on.py main` from the toolkit's folder; the spidertron must be at home first): within reach of Vulcanus' five packs: worker-robots-speed-4 (250), worker-robots-storage-3 (450), research-speed-6 (500), then mining-productivity-3. Engine units (10 s each) are the brake of the blue packs.
2. A second rocket (50 of 50 parts) stands ready. A platform over Vulcanus must have a gun and rounds in its first load; the science station (about 750 kg) might fit one mixed load, which the game's own requests do not make: not tried.
3. 1,100 space packs lie at Nauvis' pad and 2,800 in Orbit's hub. A ship back to Nauvis would open every study that needs space science, and bring copper home.
4. Watch the calcite (29,000 under each drill) and the coal (131,000 in reach): nothing reports a dry drill.

## Log (game time)
- 14:00 oil works; 17:56 first blue packs; 24:40 iron drill moved, a second one; 29:12 advanced oil with fluid switching.
- 0:12 plant built; 0:47 red science; 2:28 iron line; 3:02 circuit network; 3:06 copper line; 5:07 control block runs assembler and furnace.

## Second job: a second game from the kit (the first game's save, 101h, was lost with its machine)
The log above is the first game's. The second replays its steps with what they taught, in another order; its own log:
- 0:18 electric drill; 1:57 circuit network; 3:12 control block on assembler 1 and the furnace; 5:30 assembler 2; 11:20 oil; 15:00 blue packs.
- **Raised:** electric drills 1 -> 2 at 1:57 (copper ore gone); 2 -> 3 at 20:19 (the iron drill's ground mined out, ore falling from 1000 to 360).
- 25:12 advanced oil with valves; 25:51 speed modules; 29:35 electric furnace; 36:00 purple packs; 49:53 beacon; 58:33 ore trunk (step 34); 69:10 automation-3; 71:47 assembler 3 (its wires only at 83:40, see Learned).
- **Raised:** electric drills 3 -> 4 at 25:59 (stone line, none was mined); 4 -> 9 at 44:45 (iron ore at 0, six on iron); 9 -> 10 at 64:34 (copper ore ended, all furnaces locked; four on copper). Worn-out drills are moved, not added to (step 40).
- **Raised:** boilers 1 -> 2 and steam turbines 1 -> 2 at 82:30: the last fuel cell burnt, 2.9 MW asked, 2.05 MW left.
- 51:00-52:30 stood still, no coal (the moved burner drill had no first fuel). 63:00-64:30 stood still, copper ore ended. 66:30 blackout: fifty spent cells filled the reactor (step 36 should run right after step 16).
- 68:44 pipe fields as oil buffers; 80:00 basic oil; 81:44 the one pumpjack on a fresh well.
- Still one of each: assemblers 1, 2, 3, stone, steel and electric furnace, plant, refinery, pumpjack, tank, lab, beacon, roboport, reactor, heat exchanger.
- **Next:** rocket silo (study at 27 % at 82:33), platform, space packs, logistic-system, then planets. Science reached: red, green, blue, purple (at 82h; later space, military, metallurgic).

- 90:02 silo study; 101:43 silo stands; 109:55 first platform ("Orbit"); 117:08 first space packs at the pad; about 120h lab busy all the time.
- **Raised:** electric drills 10 -> 14, boilers and steam turbines 2 -> 6 at 84:01 (low power, the last cells burnt: a coal station, 7 MW, step 44). Drills 15 at 98h (iron at 0, three of four iron drills dry).
- 115:44 blackout: three coal drills dry; step 50 (robots of the spider, a black start) had power back within minutes. Coal is now in the hourly check.
- About 123h-137h the platform stood still: its hub was full of asteroid chunks (they do not stack) and the crusher could not empty itself. Pods of chunks were dropped to Nauvis, limits 60 -> 15 (step 52).
- 129h bullet damage 3; 132h shooting speed 3.
- **Raised:** pumpjacks 1 -> 3 at 147:00 (step 56). A real stall: from 142h on no rocket fuel at all, the well was down to 2 crude a second and six rockets waited.
- 141:22 second platform ("Ship") up, its floor on the way (step 54).
- 150:50 blackout again: four of five coal drills dry at once. Step 50 (now it takes the coal out of a storage chest first) had power back in five minutes; the drills stand in the rich middle now.
- **One replayed hour.** 151h-152h40: a belt to the northern copper (431,000) was built (failed_north.py). The walk made the game generate ground with six nests, and half an hour later big biters (evolution 0.73)
  had killed the power station, the roboport and the spidertron. The run was set back to its own save of 150:58 and goes on without the north. Everything after that time belongs to the replay.
- **Raised:** electric drills 15 -> 17 at 151:10 (copper: three of four dry; coal: four of five dry).
- 151h: copper is the end of the home ground, 29,000 ore: productivity modules in assemblers 2 and 3, science held back (step 57).
- 156:48 the ship stands complete. 163:01 copper scraps, six drills on them (step 60; 17 drills in all). Pumpjacks 3 -> 2: one goes to Vulcanus.
- 167:00 and 167:28 blackouts, coal once more (step 62: a paste does not turn belts that stand; take them up first). Back at 167:41.
- 168h robots for Vulcanus out of the roboport (step 63). 169h-171h all furnaces stood still: 233 copper ore in storage counted as ore at hand (step 64).
- 172h the last three copper scraps (step 65). 177:19 **the northern copper after all** (step 66): one drill, 217 belts. The ground a spidertron calls into being reaches two chunks about it, so it stopped at (-1,-187) and no nest came up.
  Two replays of a few minutes from my own save s65: the first path went 5 tiles too far east and a nest stood there; then four poles out of the robots' reach.
- 188h that drill moved to 58,000 ore, beacon taken up (half of all power), coal drill moved (step 67). No limit raised since 163h; drills standing now 15.
- 189:15 the ship flew to Vulcanus with the spidertron: arrived, but gun, collector and half the ship were shot away, and **the hand that feeds the gun threw the spidertron overboard once the gun was gone**. Game set back to save s67 (189:15, before the flight):
  the hand has a filter now, 440 rounds, and bullet level 4 is studied first.
- 194h-199h grenades and walls enter assembler 3's list (step 69), bullet damage 4 and shooting speed 4 studied.
- 199:35 **the ship reached Vulcanus unhurt; 199:54 the base stood; 200:24 metallurgic packs unlocked** (foundry and big drill made on the way). Then two losses in one trip: the spidertron walked after rocks into demolisher ground (x < -96) and died,
  and the ship, sent home with 202 rounds, was lost. Set back again to s69/s70 (before the flight). Steps 58 and 59 ran through in the real game as on the bench and will be run again; rocks in or beside a territory are now left alone.
- 202h a cargo bay on the ship (step 71): twenty slots for 1,000 of each pack, so the ship need not come back. (A rocket lifts 50 piercing rounds: ammunition for a way home costs ten rockets.)
- 203:53 blackout: the pack orders ate 25,000 coal in ten hours, three of four coal drills dry. The spidertron came down again from the ship; step 72 had power back in three minutes.
- **Raised:** solar panels 2 -> 50 from 204h on (step 73), after that stall. 23,000 coal is the last within reach.
- 213h the northern drill had eaten its 50,000; one step further at x 0.6 the spider woke a nest again (set back 2 hours, s73); a last 9,000 taken from x -2 (step 74). 380,000 stay out of reach of a spidertron west of x 0. 2,400 solid fuel filled the chest at the belt's end: it has a filter now.
- 224:14 the spidertron on board again (step 75), 500 red, green, blue and 1,000 space packs in the hub, 480 rounds. 226:02 Vulcanus, unhurt; 226:09 the base stands; **226:40 metallurgic packs unlocked** (steps 58, 59; same steps as the first time).
- 226:50 packs down to the lab there (step 76). 422 metallurgic packs out of rocks by 232h (step 70), then no copper ore within reach; 232:47-233:30 a lava line (step 77): 91 pipes and the pump cast and made there. Stone filled all chests and stopped the foundry for five hours.
- **239:16 asteroid reprocessing studied: 500 red, green, blue, space and metallurgic packs.** The last science reached.
- About 230h the ship, parked over Vulcanus with 288 rounds, was destroyed. The spidertron now stays on Vulcanus till a silo stands there, and home (0 copper ore, no spidertron) can make nothing that needs copper.
- 239h50 landfill is known and turns 50 stone into one piece: 4,700 stone out of the chests in 12 minutes (assembler 2 by hand order). From then on lava has a sink.
- 240h-243h48 (step 78) by hand orders on the two machines there: 1,300 cable, plates, gears, 200 circuits, 30 deciders, pumps. **243h50 Vulcanus lives on lava**: the foundry (nine recipes) and assembler 2 (twelve) switch by circuit; first green packs there. My mistakes: the flush button emptied the iron tank (23,000); the valves fed longer than the out hand could clear, so 40 iron barred the copper: they now feed for the first 12 s of a turn.
- 245h30 quality module studied (red and green packs of both planets), then toolbelt, efficiency module, explosives.
- 247h20 the repaste of step 78 had set the plant's steam target to 0: the turbine ran dry, half a day of low power. `vlay` keeps row 0's orders now.
- 248h27 (step 79) **oil out of coal**: refinery (made there, bricks from a stone furnace beside the lab), the chemical plant moved north under five tanks with a bus of five valves. Three faults found and mended: request chest out of the robots' area; a valve opened for the plant's own product; steam with nowhere to go barred the light oil. 250h02 both crackings run.
- 249h05 (step 80) the big mining drill on the calcite with two solar panels.
- 250h08 first 12 blue packs made on Vulcanus; 255h45 advanced combinators, then construction robotics and electric distribution 2 studied with packs of lava, coal and acid alone (step 81 keeps the base going, calcite and coal by the spider).
- 259h21 (step 82) assembler 2 has a door for acid, water, lubricant and light oil. 259h29 the lava recipes are chosen by circuit at last (their first product is stone).
- 262h-264h concrete, low density structure, 1,100 steel. 101+32 iron ore for concrete out of the last safe rocks (step 84). 264h36 a combinator with wires of the old layout doubled the clock for five hours.
- 266h20 twelve more robots made there (22 now). 267h blackout for an hour: gas in the plant's door barred the acid. `unbar` in step 81 looks at the three doors every two minutes and uses the flush button (about 1 to 3 times an hour at first).
- 268h30 all chests full of stone and calcite: landfill back on the list.
- **275h07 a rocket silo stands on Vulcanus** (step 85): 206 processing units, 202 electric engines, 1,040 concrete, 1,211 steel, all made there by one foundry, one assembler 2, one chemical plant, one refinery and one stone furnace.
- 277h46 both small coal drills on Vulcanus had dug their ground empty (a real stall): step 86 moved the big mining drill to the middle of the coal field and the two small ones to the calcite; no drill added. **Raised:** solar panels at the mines to 6 for them.
- 278h50 five speed modules made there, 3 in the chemical plant (speed 1.6), 2 in assembler 2 (1.05). 281h45 a beacon was ordered and given up (red circuits at 0; 50 game minutes lost).
- **284h36 the first rocket launched from Vulcanus** (step 88, about nine hours after the silo stood): 60 floor pieces, 20 processing units and 20 steel as a starter pack; the platform "Forge" is in orbit there. It is only the kit: hub and floor, no machines.
- 285h26 (step 87) assembler 2's list swapped for production science: rails, electric furnaces, productivity modules. The two new combinators for cast iron sticks were never made (circuits at 48, half an hour lost waiting); assembler 2 cut 400 sticks by hand order instead.
- 287h21 production packs of Vulcanus in the lab: elevated-rail (needs 100 of them).
- 291h elevated-rail studied on Vulcanus' own production packs. 291h33 the list swapped again (step 87 `utility`): **292h first utility (yellow) packs, a colour this run had never made**; frames, processing units, density structure; worker-robots-speed-3 needs 150 of them.
- 294h-297h my mistake: the steam target lowered from 30,500 to 24,000 to free plant turns. The turbine's tank takes the first 25,000, the plant's own tank ran dry, no water, all stood still for two hours. Set back.
- By 297h47 the platform "Forge" was gone: a bare platform over Vulcanus is shot to pieces by asteroids within 13 hours. It wants a gun with rounds from the first hour. A second rocket has stood ready since then (50 of 50 parts).
- 299h (step 87 `all`) **one list for all five packs made on Vulcanus by assembler 2** (red, green, blue, purple, yellow; landfill as the sink): 19 recipes on assembler 2, no swapping any more. The lava pipe goes under the six new columns.
- 301h54 worker-robots-speed-3 studied: 150 yellow packs. Then worker-robots-storage-2, logistics-3, research-speed-5 in the queue (purple).
- 303h44 (step 89) Vulcanus' assembler 1 (first of its tier there) makes nothing but green circuits: 0 -> 670 in stock in half an hour. Its out hand stood half a tile outside the pole's reach for two hours.
- **Raised:** solar panels at Vulcanus' base 3 -> 13 at 305h03 (step 90). Real stall: plastic at 80 and falling, the one chemical plant spent two turns of five on steam (1.5 MW from the turbine).
- **307h10 (step 91) the plant's turns were three quarters empty.** The acid valve stood open for 28 ticks of a turn of 1,800 (I had taken the clock for coarser), so a steam turn made two runs of 1,000 and idled; gas and light oil came as a trickle out of nearly empty tanks. Valve open for 900 ticks, plastic and cracking only from 1,500 in the tank: plastic 0 -> 524 in an hour, with production science drawing on it. This had braked everything since 249h.
- 309h11 (step 92) Vulcanus' assembler 3 (first of its tier there, its four speed modules made there) makes only red circuits.
- 309h14-310h50 the calcite at the two small drills was mined out and nobody looked: no steam, no iron, blackout at night. Step 93 moved the site 13 tiles south to the field's middle (29,000 under each drill); no drill added. Step 81 fetches from 500 down now.
- 312h08-313h20 no coal: I stopped the loop (step 81) in the middle of a trip and the spidertron stood at the coal with 2,400 aboard. Look where it stands before the loop is started again.
- About 312h30 worker-robots-storage-2 studied (300 purple packs, all made on Vulcanus). Then logistics-3 (31 % at 314h24), research-speed-5 waits behind it.
- 313h30 red circuits 2 -> 218 in an hour with assembler 3: green, red, plastic and packs all flow at once for the first time.
- 318h30 (step 94) Vulcanus' beacon (the only one there) with two speed modules, between assembler 2 (1.05 -> 1.5) and the foundry (-> 4).
- By 319h30 logistics-3 studied (300 purple packs); research-speed-5 at 13 % by 319h35.
- **By 326h28 research-speed-5 studied (500 purple packs in seven hours); 98 studies in all.** Last save: s101 (326h28), spidertron at home, study queue empty. Packs made on Vulcanus in all (game's own count at 325h06): red 2,133, green 2,051, blue 1,636, purple 1,251, yellow 225, metallurgic 504.
- 326h28 the game taken up again from s101 (a few real minutes only). Queue: inserter-capacity-bonus-3, braking-force-1, worker-robots-speed-4 (yellow). Orders on assembler 2 now: belts 100, inserters 80, engine units 40, so green and blue packs keep pace.
- **330h06 last save: s102.** inserter-capacity-bonus-3 and braking-force-1 studied (100 studies in all); worker-robots-speed-4 at 31 %. Spidertron at home.
- 330h07 green packs were at 0: inserters rank below the parts of the yellow packs on assembler 2's list. Orders for frames, processing units, density structure and electric engines cut to 2 to 10: worker-robots-speed-4 went from 31 % to 51 % in half an hour. **331h21m45 last save: s104**; that study done / progress now: false 63 %.
- **Productivity modules leave assemblers 2 and 3 by themselves**: a recipe that does not allow them (inserters, combinators) throws them out. Step 57 lasted minutes.
- Assembler lists (step 51, 53): 31 recipes is the most a row can hold (bits of one signal). With 33 the best ones never ran.

### Only drawn or run on a bench so far (free items)
- `lib/ship.py`, `bench/v3.py`: the ship (one each of thruster, plant, crusher, collector, gun, tank). Oxidizer let through 20 units every 120 ticks, 400 piercing rounds: bullet level 2 reached Vulcanus 2 of 2, battered;
  level 3 2 of 2 and level 4 1 of 1 with nothing lost, in 400 to 460 s, 228 to 260 rounds used. Speed throttles mostly lost the ship.
- `58_landing.py`, `59_start.py`, `bench/vb2.py`: landing to metallurgic packs in 25 game minutes, all Vulcanus unlocks by deeds, 10 packs before tungsten or carbon ran short.
- `lib/vulcan.py`, `bench/vb1.py`: the Vulcanus base, one of each, from cold: 55 metallurgic packs in 14 minutes. Ores come out of volcanic rocks (big 5, huge 9 tungsten ore on average; 13,000 within 320 tiles), no lava, no worm.
  Power is acid and calcite made to steam. It also made its own foundry (a flush of assembler 2's door first: `door`).
- `lib/space.py`, `bench/s1.py`: science platform with one collector, one crusher (recipe by circuit from the hub's stock), one assembler 1, four solar panels: 600 space packs an hour.
- `bench/s2.py`, `bench/s3.py`: silo, starter pack, platform filled by rockets, packs down to the landing pad: 4 rockets in all.

### How the limit is counted
One of each over the whole world until space science ran; from the first platform on (109:55) one of each per surface. So Orbit has its own assembler 1, crusher, collector; the ship its own gun, thruster, plant, tank, crusher, collector; Vulcanus its own set.
The spidertron stays one: the base's own flies to Vulcanus.

## Rebuild
`fk sim start --kickoff --folder .game/main`, then `python challenge/NN_*.py main` in this order: 01 02 03 05 06_parts 06_brain 07 08 10 `09 go` 11 ...
(04 and 06_fix belong to the first game.) Second game's order: 01 02 03 05 06_parts 06_brain 07 08 10 `09 go` 31 32 15 16 36 33 34 35 `19 go` 37 38 39 40 41 42 43 44 26 45 46 47 27 48 49 51 52 53 56 54 60 62 63 64 65 66 69 71 72 73 61 67 (board and launch the spidertron: `spider board`, `launch`) 74 75 68 58 59 76 70 77 78 79 80 82 83 84 85 86 88 87 (`all` at once) 89 90 91 92 93 94 (81 runs in between). To step 9 it takes about fifteen minutes.

## Learned
- **A machine pushes what is in its fluid box back into the pipe when its recipe changes**, and a recipe whose only fluid is water joins both input ports of a plant, so water ran out of the second. An open pump right at the port stops both: the leftover is voided.
- Pumps built before their wires run open for a moment. A shared pipe has to be taken up and relaid once everything is wired.
- A recipe chosen while its fluid cannot come holds its machine for ever (lubricant waiting for a refinery jammed on gas). Fluid recipes get only some of six turns of a slow clock (`phase`).
- One port, several fluids, no flush pump: a valve pump lets in one 20-unit pulse at a time while the machine holds little of it, shuts six seconds before a switch, and the machine drinks the pipe empty (under 2 s at any length). A machine's own box takes four runs' worth and is voided by the recipe change.
- A plant's left port is water in every two-fluid recipe; a recipe with one fluid takes it at either port.
- A refinery with `read_contents` shows its fluids on the wire: its box only fills when the pipe behind it is full, a level gauge without a tank.
- A stone furnace that is the only maker of iron can lock itself: half a steel run inside, no plates left. Steel now asks for fifty plates in stock.
- A shorter recipe list leaves stale columns that still vote (196 red packs): `tidy` orders them out.
- A paste writes the target combinators anew: order things after the paste.
- An assembler ignores the count of recipe signals and picks by the game's item order; reading its ingredients back mixes into its own choice. So the choice is made before it.
- Inserters cannot load a spidertron and `carry` is refused; its own logistic requests (toolkit `spider.lua requests`) work.
- A circuit or copper wire over nine tiles is dropped without a word; `BP.check` prints it.
- A paste over a standing inserter does not upgrade it; order the upgrade.
- **Stock that cannot move is worse than none.** With ore on a belt and barred from the request chests, 888 copper ore in storage kept "copper" chosen in all three furnaces after the drill ran dry: nothing was smelted for 90 minutes. And the chest at the belt's end is what tells the network there is ore: without it no furnace chooses that metal.
- The logistic area ends at y 33: an out-chest half a tile outside kept 660 plates.
- A machine pasted apart from its block has no wires to it. Paste the whole row again.
- Smelting is the ceiling (about 6,300 plates an hour with one of each furnace): high plate targets fill the lulls.
- A plant with one oil port loses the turn after a burn-off turn: the rest in the pipe bars the gas. No by-products, no such turns: basic oil whenever solid fuel is plenty.
- Pipes are a free tank: a field of fifty on the gas line.
- **A hub that is full is locked for good**: chunks take a slot each and nothing the machines make can come in. Keep chunk limits low.
- **Nests lie just outside the ground the game has generated** (nearest 87,-300; 83,-253; -239,-154). Nobody attacks while that ground does not exist; a walk or a radar calls it into being. Survey on a bench copy with the same seed instead.
- Look at how much ore is left under the drills, not only at whether they run: drills set the same day on like ground run dry in the same hour.
- A pump with nothing but "off" still holds up to 400 units and lets them go; at a door shared by two fluids flush the pump too.
- A valve's `below` counts one run plus what the box holds: a run of 50 with `below` 30 never opens it (lubricant barrels held assembler 2 for five hours).
- `pipes(b, [(x, y)])` with one point draws nothing; write the point twice.
- Lubricant until its pipes are full locks the plant: the last 10 units find no way out and a machine that holds a leftover takes no new recipe (154h). Flush a few of its pipes; stop the batch at 2,900.
- A condition "stock under target" needs the target on that row's own combinator: solid fuel from gas asked for rocket fuel's target, which only assembler 2's row had, and never ran (found at 163h; `targets(g, 0, rocket_fuel=500)`).
- A hand that feeds a gun, with no filter, empties the whole hub overboard once the gun is gone.
- `spider deploy` lands with "trash unrequested" on: all it carries that is not asked for goes to its trash slots at once. Ask first, `trash=no`.
- A furnace that runs out of fuel with a half-fed load, its hand holding plates, is locked: a coal request straight into its fuel slot frees it.
- **Ore fields before science.** 1,000 packs of each colour burn 25,000 coal and 17,000 copper ore. Count what lies under the drills before an order of that size.
- A chest full of a by-product stops a machine for good: lava gives 15 stone a run, rocks as much stone as ore. Plan the sink (or enough chests) before the flow.
- A ship that waits in orbit goes on shooting: over Vulcanus 288 rounds lasted four hours. Send it away or feed it.
- A valve that opens on what a machine *holds* also opens for what it *makes*. Let it follow the parts the row asks for.
- The robots' area is 25 tiles from the port's centre; a chest outside it takes requests and gets nothing, and nothing says so.
- A turn must outlast the robots' way: 20 seconds were too short for one piece of calcite with ten busy robots.
- A drawing that is pasted again writes its own (zero) targets: always go through `vlay`/`relay`.
- **Pasting over a combinator adds wires and never takes any away.** When a layout moves a combinator onto the place of another, take the old one up first.
- A list of parts needs its by-products' sink on it all the time, not only while it is short.

- **Before adding machines, count what the one you have really does**: sample its recipe and status every few seconds for ten minutes. Step 91 (four numbers changed) brought more than ten solar panels did.
- A pump draws a trickle from a nearly empty tank: start a fluid recipe only when its tank holds a good stock.
- A machine's out hand needs power too: check every hand's own place against the pole's reach (seven tiles square for the medium pole).
