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
| guns | 71:29 | military science in the town, projectile damage 3 and shooting speed 3 |

The final files were edited after some of these plays; no fresh run of the whole chain has been made with them.
Moved by script, not by hand: a platform's hold into its first pod, a rocket's launch with cargo (`lua/spider.lua`, `lua/unload.lua`). Nothing is created.

## Only drawn, or benched with free materials
- Benched (free): the hull, the ship there and back, the camp (17 MW, iron plates), the **town** (`town_bench.plan`: in 46 minutes 4,800 steel, 4,800 concrete, 4,800 iron plates, circuits, processing units, low-density structure and a loaded rocket).
- Benched (free): gun turrets against the small demolisher (`worm_bench*.plan`): 34 to 125 guns fail, 202 with ten rounds each win in 16 seconds.
- Drawn: `metal.plan` (an outpost of three big drills on the tungsten, the spider as a cart, tungsten plate, metallurgic packs); `silo.plan` (a silo on Vulcanus), not adapted to the way rockets are loaded now.

## Next
The second demolisher (`hunt4.plan`): the tungsten lies on its land, not the first one's. Then `metal.plan`, metallurgic science. Then oil from coal on Vulcanus (simple coal liquefaction is known), so that plastic and sulfur no longer come from the island, whose reactor has about a dozen cells left.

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

## Learned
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
