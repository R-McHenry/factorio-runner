# Run 21: rocket speedrun (least game time to the first launch, Space Age on)

## What stands (25 Dec 2026, 00:10 UTC)
**The rocket is up: first launch at 2:19:26 game time, real items only** (folder p1, `launch1/`). One more thing made it go: the silo's tick box for platform requests is off on a pasted silo, `orbit.lua` sets it.

### Played from the kit, real items only
- Automation 6:18; electric drills 8:46; copper mine ~15:30; red packs from 26-30 min; `save rg` at 32:00; engine 0:37; steel row north 0:46; chemical science known 0:52; blue row pasted 0:53.
- A play with the older plan got processing units (107 by 1:36), 1,700 concrete, 239 electric engines, 10 low density structures and 1 rocket fuel, then stopped short of 6 fast inserters at 1:53, and lost its western mines to biters at 1:56 (616 entities).
- The northern guard (16 turrets, 10 magazines each) has held every attack since: 520 kills, no loss there.

- **Folder p1, plan oil3 (edited): the last study (rocket silo) ended at 2:07:00**, with 201 electric engines, 1,010 concrete, 52 low density structures and 51 fuel made by 1:50. The silo's bench had all but 80 processing units: only 180 were made, for want of sulfur. Then biters cut the power and 1,797 entities were lost. It is being replayed from its checkpoint at 1:00 with the sulfur and more rounds.

### Bench only (free items, techs given)
- The launch: a silo with its goods, a platform asked for (`game --file ../fk/library/platform.lua create name=P`), the starter pack in a provider chest. Robots bring the pack and the game launches by itself: `rockets_launched` = 1. The script's `launch` word is not needed.
- Pack, floor, silo bench and 11 rocket parts from given items.

### By hand on p1
- From 1:10 p1 got pastes, recipes and carries from the shell (third copper row, western guard, more hands). Real items only, but p1's play is no longer the plan alone. p2 plays the plan with those fixes in it.

## How to rebuild
- `design.py` (executes `north.py`) writes `out/*.fkp`, one file a stage.
- `opening.py` : `opening.in` -> `opening.plan` (kit to 32 min, ends in `save rg`). `oil.py` : `oil.in` -> `oil.plan` (from `rg` to the launch).
- `./all.sh p2` plays both in the background; logs `/tmp/play0_p2.txt`, `/tmp/play_p2.txt`. `./stat.sh p2 oil.plan` reads the record. `./oil.sh p2` replays only the second plan.
- `./bench.sh FOLDER stage...` is the free bench. `LOOK` is how often the plan's waits are looked at (120 ticks in the opening, 600 later).

## Learned
- The kit's port starts with 10 MJ of 100 and wants 5 MW. Boilers first, nothing else in the air until they burn.
- Reactor warm to 500 degrees in ~170 s with four exchangers against it and no heat pipes.
- Every hand on a mixed belt gets a filter, else it holds an item its machine cannot use.
- **Biters**: the nest near (90,-250) founds a new one near (100,-120) by ~1:20 and 80-odd small biters come down on (60,-60) at 1:21. With no guns the whole base is gone in five minutes. The first guard (16 turrets) went up at 1:21, too late: its bench stalled, because its output arm works only while there are fewer than 120 belts (`out/t31.fkp` replaces that arm).
- Studies before blue that blue does not need cost minutes one for one: concrete, advanced material processing and the medium pole tech (the kit's 93 medium poles are enough when the later mines use small ones).
- Blue rate: 12 assemblers make 45/min; red circuits were short because two first-tier board machines fed them. Three wells with advanced oil and cracking carry ~46/min.
- A stage's paste must never cut standing copper wires: files list a grow-only tree of wires.
- **An upgrade ordered on a ghost does nothing**, and lists of upgrades go stale: 20 assemblers and 45 modules lay idle for ten minutes. `up.lua` (every 20 s) gives out second-tier assemblers and speed modules by priority from what the networks hold.
- **Three nests, three sides.** North (100,-160) from 1:04; north-west (-240,-150) cut the water pump at 1:24 (blackout); west at 1:50. Sixteen guns north, eight at the water, eight at the mines, and rounds again within ten minutes: at three shots a biter the middle guns of the north row empty 5 magazines by 1:19.
- A belt that ends facing another belt feeds it: the engines' iron trunk spilled plates onto the engine return belt and halved it.
- Red circuits before engines: the oil runs from ~0:46, and circuits made before blue starts are blue later. `robots construction idle >= 13` as the gate for the next stage, instead of `when built`, takes out the idle tail of each stage.
- Opening variants tried and dropped: iron2b before the copper mine (deadlocks on the kit's copper), a third gear bench instead of the red bench (builds a minute sooner, studies a minute later), no northern port so that robots load the spider (slower).
- Budget of red circuits: 2,650 blue packs 3,975; 270 processing units 540; ~40 modules 200. Nine benches with modules make 94 a minute, so the last study cannot end earlier than ~50 minutes after circuits start.
- **Copper is the ceiling after blue starts**: the north line had 10 drills (300 plates/min); red circuits at 95/min want 480, processing units as much again.
- Studies without blue (concrete, battery, research speed) go where blue is not flowing yet.
- Wells and refineries waited for steel, and the first six furnaces for iron: the belt behind the mall now ends at them.
- Nests to the west (-296,105), (-240,-150), (-351,-11) reach the mines at 1:50-1:56.
- Robots fly 3.6 tiles/s, 50 tiles from the mall to the north: 28 s an item. The spider with its ten robots is worth more than the rest together there.
- With `CK=1` a changed plan resumes from the last checkpoint before the change: late fixes cost seconds.
- `carry` gives up when the network lacks the item: gate it with `when have ITEM >= N`.

- **Two carries of one item to one chest inside 20 s merge**: 3 x 45 sulfur arrived as 90, and processing units stopped at 180. Give each 90 s.
- Sulfur left alone fills its belt and eats the gas of the red circuits: it is let through in portions of fifty.
- Ceilings: three wells give 810 gas/min with basic oil, 1,755 with advanced and cracking, 2,457 with modules in the pumps. Iron north 1,240-1,400/min. With this layout the last study cannot end before about 1:43.
- Everything the rocket wants gets a stop at its number: 268 low density structures and 2,457 magazines were made once, out of the studies' copper and iron.
- A new `[ ]` block in a plan counts as started at the play's start, so it throws every checkpoint away. Edit later lines of standing blocks.
- A play that has ended goes on in the same planner with a plan without `from` (`tail.py`).

- `when have ITEM >= N` for the last of three lots waits for ever if the stock ends one short (333 concrete of 334): make spares.
- A carry of cable to a chest while the steel carried there is still in the air cuts the steel to half.
- A silo pasted from a layout does not ask for the starter pack: `use_transitional_requests` is off. `orbit.lua`.

- **Where the time between 0:32 and the launch goes** (found on the second night, by looking at what every bench, lab and robot does):
  - 270 pieces of coal carried to six small steel furnaces at 0:42 took all forty robots for three minutes. Left out (oil8).
  - Labs were the limit from 0:41 (32 labs, both pack belts full): the last sixteen go up with the first circuits (oil8).
  - Green packs, not blue, set the end: the launch wants about 5,200, and they came at 50 a minute. Three gear benches shared the one lane of iron green lives on. They eat from the standing belt north of them now (`gearnorth`), and the science line is first at its splitter (`sciprio`, oil9).
  - Engines hold blue at 54 a minute: speed modules go to them first (`up7.lua`).
  - Iron is the ceiling under it all (1,400/min). `iron5` puts six more drills on the southern edge (oil10). Steel was made far past need (9,000 for about 6,000 wanted): its taps stop at 500.
  - While the first 72 blue packs pile up the labs study lab speed, concrete and modules, not the advanced oil that waits for blue. Mining productivity is dropped: 250 green packs.
  - 1:00 real progress on 25 Dec: circuits row stands at 0:46 (was 0:51), first blue 0:50.5 (was 0:55), advanced oil 0:55 (was 1:00), processing units known 1:14 (was 1:24).
  - **Iron bounds the end**: about 88,000 plates are wanted from 0:50 to the launch, 1,450 a minute are made. Steel taps that hold 1,800 in stock at the end waste 9,000 of them. Speed modules in the iron drills and mining productivity pay (oil21).
  - A plan's `research` line replaces the whole queue; a tech it does not name is lost (labs stood idle at 1:20 for want of concrete). `queue.lua` with every tech named is safer.
  - Twelve chemical plants, not ten: the solid fuel plant had none.
- The tenth circuit bench stands where the circuits' tap had its chest: with both, processing units get nothing (`rctap2` puts the tap south of the belt).

## Next
1. Done: the first launch. Now oil6 on p2, the plan alone, to a sooner one.
2. Blue 60/min as soon after 0:55 as can be; copper for circuits and processing units.
3. The end: silo bench, floor and pack while the last study runs.
