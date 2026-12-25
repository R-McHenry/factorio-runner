# Run 18: tiny island

**The point.** One small island in an endless ocean: 19,400 tiles of land, no nests, no uranium, no oil but the kit's three wells. Iron 308k, copper 503k,
coal 285k, stone 129k, and then nothing. The island cannot pay for the whole tree, so the run spends it on getting off: rocket, platform, Vulcanus, whose lava is endless metal.

## The map
`python map/start.py FOLDER` makes it (seed 8, elevation_island, water scale 10; `map/map-gen.json`), with the library's own kit unchanged. Fluids: sea all round.
`map/survey.py` counted 12 seeds at four sizes; this is the smallest size at which all four ores still lie on land. `map/vulcanus.txt` is the ground of our Vulcanus round the camp (`~` lava, `^` cliff, `r` rock, `s` calcite).

## How to rebuild
```
python map/start.py ../.game/main
for m in opening base north iron3 rocket raft vulcan iron4 iron5 voyage town town growth packs hunt metal; do python make_$m.py; done     # town twice: the first writes the bill the second's pad asks for
for p in opening base north blue_run rocket raft sails voyage camp town packs hunt metal; do ./play.sh $p; done
```
From `growth` on the order was: hunt2 hunt3 hunt4 hunt5 hunt6 metal grow vita vita2 vita3 work ride guns isle isle_b port ferry gleba gleba2 gleba4 gleba5 gleba6 gleba9 gleba10 (gleba3, 7 and 8 are dead ends, kept for the record). Between them saves were copied by hand from the running game under these names, and the next plan starts `from` them: grow_half, vita_early, vita_late, vita_ends, discovered, loading, overhead, guns_done, landed_fulgora, plants_stand, silo_fulgora.
Mended live between plants and port, to be pasted after `isle3b`: isle3_fix, isle3_stone, store, store2, isle_rf, ring_c, ring_deep, sheds, ring_belts (Fulgora), jacks, wellport, panels, prod, coal3 (Vulcanus); bio_hub, bio_egg, bio_rest (Gleba, `make_bio.py`).
Saves kept by hand with `keep.sh` in this stretch: silo_fulgora, ferry_18, ferry_19, ferry_19b, ferry_21, ferry_22, ferry_23 (gleba starts here), gleba_29 (gleba2), gleba_32 (gleba3, gleba4). Later plans start from saves made with `python -m fk sim save NAME` or copied from a checkpoint: gleba_ready, agri_first, gleba_silo3, farm_runs.
`lua/gleba_run.lua`, `lua/legs.lua` and `lua/topup.lua` were edited while plays ran (the files are read at every call), so the early Gleba plans will not replay exactly with their last state.
Each play ends in the save the next starts from (`opening`, `base_runs`, `blue_runs`, `silo_known`, `pack_made`, `thrust_known`, `sails_up`, `landed`, `metal`, `town_stands`, `packs_stand`, `hunted`).
What was really played from `metal` on, because plans were mended as they ran: `town` to the save `aboard`, `land` (town.plan's second half) to `town_stands`, `packs`, `hunt` to `armed`, `hunt2` to `block_stands`, `hunt3` to `hunted`, `hunt4`. The real game's folder from `metal` on was `.game/replay`; `.game/main` holds the scout game in which the raft was lost.
`FRESH=" " ./play.sh PLAN` goes on from the last checkpoint whose lines did not change. `run_rg.plan` was a rehearsal and is not needed.
`isle.py` holds what the scripts share, `jitter.py` finds places for loose machines that the router can serve, `showmap.py`, `shipmap.py` and `campmap.py` draw the island, the ship and Vulcanus.
Looking in: `python -m fk game --sim --folder .game/main --file challenge/lua/X.lua` from the toolkit's root, X = `now` (clock, ore, stock), `stuck`, `power`, `flows`, `wants`, `voyage` (the ship), `raft_guns`, `vulc`, `camp_state`.

## Played (a game did this, from ghosts, on what the base held)
| stage | ends at | what stands |
|---|---|---|
| opening.plan | 0:23 | the kit's reactor (20 MW), burner pits, one hub, one lab; automation, electric drills, logistics known |
| base.plan | 1:31 | hubs 2 and 3; 14 iron, 10 copper, 6 coal drills; 22 + 12 furnaces; red and green science, 12 labs |
| north.plan | 2:35 | second iron line and steel, three wells and two refineries, plastic, sulfur, acid, lube; blue science (its last part was resumed from a checkpoint) |
| blue_run.plan | 5:36 | advanced oil at 2:57; blue about 15 a minute, all 12 labs busy; rocket-silo known |
| rocket.plan | 8:01 | wet hub, works hub, processing units, the silo, landing pad and starter pack made |
| raft.plan | 10:53 | the raft over Nauvis, white science (about 5,000 packs), thruster known |
| sails.plan | 15:24 | engine, nine guns, more deck; Vulcanus discovered, logistic system known. About 60 technologies |
| voyage.plan | 17:35 | fourth iron cut; the raft loaded with a camp and the kit's spidertron, flown over with 2,000 rounds, **landed on Vulcanus** |
| camp.plan | 18:48 | the camp stands: well, 175 tiles of acid pipe, three steam turbines, two calcite drills, tungsten carbide, the **first two foundries made there**; the raft home with nine guns |
| town (+ land) | 24:17 | seven mixed rockets, the raft over and back (unloaded in five minutes), the **town on Vulcanus**: lava to iron, copper, steel, cable, concrete, circuits; four more foundries made there; home: the last 12.7k iron ore under five new drills |
| packs.plan | 29:21 | third trip; the **science quarter on Vulcanus**: red, green, blue packs and eight labs. construction-robotics, research-speed-3, utility-science-pack, modules, toolbelt, railway, explosives, accumulators, automobilism researched there; three big mining drills, tungsten-steel known |
| hunt (+ 2, 3) | 36:28 | 209 gun turrets and about 3,000 piercing rounds made in the town, set by the spider; a **small demolisher killed** (149 guns left) |
| hunt4, 5, 6 | 41:33 | the second and third small demolisher killed (the third on the tungsten field: guns set as bait on the dead one's land); the oil works meanwhile: coal belt, liquefaction, plastic, sulfur |
| metal | ~44 h | an outpost of three big drills on 100k tungsten ore, the spider as cart; tungsten plate, **metallurgic science** (some 1,000 packs so far) |
| grow | 45:50 | batteries, advanced circuits and logistic robots made in the town |
| vita, vita2, vita3 | 58:45 | twelve new calcite drills, electric engines, rocket fuel; **a second rocket silo, on Vulcanus** (51:50); 237 robots; the raft pressed 640 white packs over Nauvis; **Fulgora discovered** (~62 h) |
| ride | 70:21 | the raft loaded with a camp and the spider by Vulcanus's own silo, in two visits |
| guns | ~75:15 | military science in the town, projectile damage 4 and shooting speed 3: with these she flies Nauvis, Fulgora and back without losing a gun |
| work (+ coal2) | ~66 h | twelve new coal drills on the coal belt's west end; the raft's press as a pack maker |
| isle, isle_b | ~76:45 to 91:42 | **landed on Fulgora, on a second tiny island** (48 by 60 tiles, a vault in the middle, 47 M scrap). Three big drills, scrap recyclers and a belt ring; steam from the scrap's ice and solid fuel; accumulators charged by lightning; the vault mined and recycling known; holmium plate; `electromagnetic-plant` known; **four electromagnetic plants made there**; the first supercapacitors |
| port | ~101:25 | **electromagnetic science** (586 packs by 101:30); two rich geysers, a port and 18 panels on Vulcanus; the raft brings electric engines, and a **third rocket silo is made and stands on Fulgora**; the first technologies with production in sight |
| ferry | ~117 h | the raft as a ferry: white packs pressed over Nauvis, electromagnetic packs from Fulgora's own silo, both to the labs on Vulcanus; `lightning-collector` (the first technology with electromagnetic packs, ~113 h), **Gleba discovered** (~117 h); production packs on Vulcanus (`out/prod.fkp`, ~104 h), a third coal row (`out/coal3.fkp`) |
| gleba | ~119 h | **landed on Gleba, the fourth planet** (00:38 UTC): port, pad, one hub, 33 panels, the spider; jellynut, yumako, agriculture, heating tower and biochamber known by gathering |
| gleba2 | given up at 124:50 | the raft brought robots, chests and guns; the spider was lost at the nest (see Failed). Played again from its checkpoint at 121.1 h (save `gleba_32`) as **gleba3** |
| gleba3 | given up at 124:37 | the spider's round (turrets, fruit, nest, home) stepped every five game seconds by `lua/gleba_run.lua`: the nest fell in under a minute, but the one egg lay in the wrong chest, hatched, and the wriggler killed the spider |
| gleba4 | to 123:43 (save `gleba_ready`) | camp guards, iron smelted from the spider's own ore, chests' lists. On Vulcanus **scrap-recycling-productivity, productivity-module-2, speed-module-2** researched |
| gleba5 | to 125:12 (`agri_first`) | both small nests killed, **the first two biochambers**; 292 bioflux, which unlocked bioflux processing and **agricultural science**; a third nest, eggs bred, four biochambers standing, **the first 10 agricultural packs** |
| gleba6 | to 129:32 (`gleba_silo3`) | a silo's materials flown in (steel, bricks, engines, processing units; 1,000 concrete mixed on the spot), a panel field on its own poles, **a rocket silo made on Gleba** (the fourth) |
| gleba9 | to 130:08 (`farm_runs`) | **an agricultural tower on natural soil at (-12,222)** with its own panels: up to 2,400 yumako a trip, the spider empties its chest |
| gleba10 | running | eggs again, agricultural packs in the slow night light; the raft with a spare thruster, panels and robots on her way to fetch the packs for the labs on Vulcanus |

The final files were edited after some of these plays; no fresh run of the whole chain has been made with them.
Moved by script, not by hand: a platform's hold into its first pod, a rocket's launch with cargo (`lua/spider.lua`, `lua/unload.lua`). Nothing is created.

## Only drawn, or benched with free materials
- Benched (free): the hull, the ship there and back, the camp (17 MW, iron plates), the **town** (`town_bench.plan`: in 46 minutes 4,800 steel, 4,800 concrete, 4,800 iron plates, circuits, processing units, low-density structure and a loaded rocket).
- Benched (free): gun turrets against the small demolisher (`worm_bench*.plan`): 34 to 125 guns fail, 202 with ten rounds each win in 16 seconds.
- Drawn: `metal.plan` (an outpost of three big drills on the tungsten, the spider as a cart, tungsten plate, metallurgic packs); `silo.plan` (a silo on Vulcanus), not adapted to the way rockets are loaded now.

## Next
The agricultural packs to Vulcanus by the raft (legs 45 to 52 in `lua/legs.lua`), then `tree-seeding` (50 packs) and `carbon-fiber` (500). More power and robots on Gleba; a second tower for jellynut on the natural soil at (20,-212).
Agricultural packs live one hour.
Fulgora's bound is holmium ore, one in a hundred pieces of scrap; the ring's bound is what its four eaters can clear.

## Failed, and mended
- The first blue_run froze at 90 % of rocket-silo (7:20). The second iron mine lay on the thin south edge of the ore and was dug out by about 5:40; no iron for gears, no engines, no blue,
  and the red and green belts simply backed up. `make_iron3.py`: eight drills on the thick ore north of the first mine, fed into the old mine's belt.
  On a finite island count the ore under each drill before placing it (`resource` amounts, not tiles).
- At 13:30 the reactor stopped for good: fifty spent cells lay in it. A hand and a chest take them out.
- By 16:00 every iron drill was dry with 38,000 ore left: both rows missed row y=37 by half a tile (`make_iron4.py`). The arm making space-platform foundation went on eating 34 steel a minute long after the last tile was laid, and all ore ran into steel until the belt was turned.
- The raft pressed no more rounds at 644: its hub was full, eight of 59 slots white packs. They came down, and furnaces took the white makers' places.
- The raft was lost once waiting over Vulcanus: 38 rounds a minute fired, 19 made. She drops her pods and leaves in the same two minutes. A leg costs about 1,000 rounds.
- The town's bench died twice of one loop: robots' charging pulled the grid down, so the calcite drills slowed, so the steam stopped. The well lives on panels of its own, and the town's grid is not joined to the camp's.
- What looked like a lava pool on my map was cliffs drawn with the same sign.

- Town, first try: the raft took 13 hours to load, because the silo's own loading sends only full tonnes of one item. `lua/topup.lua` asks robots for a mixed load on the standing rocket: 90 minutes.
- Town, first try: the pod with the landing pad lay unopened an hour (the order to empty it reached one tile past the spider's robots and was refused each minute); the raft shot itself dry waiting.
- The petroleum tank filled and stopped the refineries, and with them rocket fuel. The light oil's cracker went, the tank was set anew.
- Two workshop chests ate the circuits and steel meant for the first foundries, a pack hub the inserters meant for its own arms. What is scarce must be asked for by one chest only until the makers stand.
- An asteroid took two floor tiles from over the raft's buried fuel pipe; the thruster ran dry and she could not leave. She now carries twelve spare tiles.
- The first gun block broke: 35 of 198 guns empty, the rest with six rounds. Ten in each won.
- The outpost and the spider were lost at once: `lua/lands.lua` shows whose land a chunk is; it was not looked at first.

- The scrap ring stood still three times. First the eaters gave back onto the lane new scrap falls on; then three drills dropped more than four eaters clear, the return chests filled and nothing moved; then a clearing box took its substation. It runs on two drills. What no one wants (ice, solid fuel) fills its chest and then circles for ever: every hand that is full is drain lost.
- A water line's underground end stood in the middle of the solution's underground run and cut it: the router does not see a tunnel that lies crosswise under its own exit (`out/isle3_fix.fkp`).
- `can_place_entity` for a chest says yes on top of another chest (it would be swapped). 134 accumulators went down over six chests before that was seen; `chart.lua` now looks for chests first.
- The electrolyte plant's stone chest lay a tile and a half past the robots' reach and stayed empty without a word (`out/isle3_stone.fkp`).
- The pad on Vulcanus asked for twenty electric engines itself and pulled them out of the raft's hold as fast as the silo sent them up: ten hours lost over Vulcanus, and the thruster with them. Never let the pad below ask for what the ship is waiting for.
- The spider was lost on Gleba (~123.6 h): it was walked by hand to a small nest, the guns' ghosts did not fit on the wet ground, and in the 40 seconds spent looking, 40 game minutes, one small wriggler ate it. The game was taken back to the checkpoint at 121.1 h and played again. What fights must be stepped by a rule in the plan, not by hand.
- **Going back.** On Gleba the game was taken back to an earlier save eight times: twice the spider had died at the camp or the nest, once in a grove 57 tiles from a large nest, twice the eggs had been shared out wrongly, three times the raft had lost her thruster. The hours in the table are those of the line that was kept. How many eggs a nest drops (1 to 3) came out differently each time; that was not chosen for, but it did differ.
- The raft can no longer wait over a planet: after ten to twenty minutes over Fulgora or Vulcanus an asteroid takes the thruster. She now turns round at once, or takes the one rocket that stands ready, and carries a spare thruster.
- Two launches need 100 low-density structure for their own rockets. Both Fulgora and Vulcanus ran out of it while loading, and she waited.
- A borrowed arm (iron sticks instead of pipes) stopped blue science forty minutes later: no pipes, no engines.
- Gleba: a hand can be left holding what spoiled in it, and then its machine stands for ever; request chests keep what spoiled in them. `gleba_run.lua` rebuilds such hands and lets the chests throw out what they do not ask for.
- Gleba: twenty robots on 60 panels are the real bound. Spoilage hauled to the emergency nutrient maker (25,000 pieces) and one trip of 2,400 fruit each took all of them for a night, and the eggs died of it.
- One machine without a cap (processing units: 2,100 in stock) ate every circuit of the town.

## Learned
- A pole or substation pasted on its own comes without copper wire: `lua/wire.lua` joins two poles.
- Two geysers at 60 % and 44 % starved six turbines; new jacks on geysers at 290 % and 330 %, twenty tiles on, ended it. Geysers run down: look at the yield, not at the count.
- Lightning is the best power on Fulgora: 170 accumulators hold 850 MJ, which carries the camp through the day.
- The kit has no furnaces: the hub's first job is six of them. Hub = one requester chest, four machines, two shared output chests (provider chests need blue science, the kit has ten).
- An arm that changes its recipe is taken down whole and built again; otherwise a hand can keep holding the old item.
- A burner drill on a patch's edge digs its four cells out in half an hour. Pits go on rich ground.
- The game runs about 150 times real time here, so waiting is cheap and a small factory is enough.
- 12 labs burn 14 silo packs a minute; past 15 packs a minute more science needs more labs, not more factories.
- Two consumers cannot share one belt lane pair in the router: iron and steel, plastic and sulfur need ports of their own.
- Take poles down only after their replacements stand: a pit's poles were also the south-west roboport's supply.
- A cargo pod holds ten stacks. What does not fit stays aboard and nothing says so.
- A spider's robots do not put robots into a roboport; a hand from a chest or a landing pad does.
- 57 volcanic rocks gave about 340 tungsten ore: three foundries' worth.
- A pipe beside a pipe of another fluid joins it: the router does not see what was laid by hand, so those cells are kept off.
