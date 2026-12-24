# Run 21: rocket speedrun (least game time to the first launch, Space Age on)

## What stands (24 Dec 2026, 21:50 UTC)
**No launch from real items yet.**

### Played from the kit, real items only
- Automation 6:18; electric drills 8:46; copper mine ~15:30; red packs from 26-30 min; green 60/min from ~36 min; first steel 34:50; north steel row 45:30.
- Blue packs from 1:03, 26-46 a minute. Advanced oil 1:09:30, processing unit tech 1:22:30.
- Both plays that got past 1:20 were ended by biters at 1:21-1:30 (below).

### Bench only (free items, techs given)
- The whole north (oil 1,800 crude/min, steel 89/min, circuits, engines, blue, rocket goods) pastes without overlap and runs.
- The launch: a silo with 50 of each good given by hand, a platform asked for (`game --file fk/library/platform.lua create name=P`), the starter pack in a provider chest. Robots bring the pack to the silo and the game launches by itself: `rockets_launched` = 1 and the platform's hub stands. The script's `launch` word is not needed.

### Only drawn, never run from real items
Processing units, low density structures, rocket fuel, concrete, silo bench, platform foundations, the pack.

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
- `carry` gives up when the network lacks the item: gate it with `when have ITEM >= N`.

## Next
1. Hold the 1:21 attack; run the rocket goods from real items; first launch.
2. More crude (speed modules in the pumpjacks), then more blue than 45/min.
3. Red packs above 54/min; a faster opening.
