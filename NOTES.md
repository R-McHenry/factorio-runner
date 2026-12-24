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

## What went wrong, what tends to work
- **Iron before the foundries is the whole start.** Every early stop was iron: 294 inserters for green packs ate more than all the buildings.
- A spider on a nine-stop tour fills its trunk with stone by the fourth stop, and its robots drop the rest: 1,560 iron ore lay on the ground.
  Two to four stops a trip, then home to unload (`tour.py`, trips g to l).
- The spider's autopilot stops for good at a lava shore. Walk each stop first on the rock-free copy.
- Do not take the ore furnaces down before the foundries cast: p3 once stood with 600 ore and nothing to melt it.
- A block of `on ... repeat` rules never ends, so what follows its `( )` never runs: save and stop belong in the building track.
- A hand keeps what the last recipe left in it: take it up, change the recipe, lay it again.

## Benches (free parts, another game, nothing of it enters the run)
- `bench_station.py`: the station over Vulcanus, 80 minutes at a time. What it taught:
  - Medium asteroids come to a station that stands still. Unarmed it is gone within the hour; a bare hub loses 650 of 5,000 health in 30 minutes.
  - A hub never lays a tile that would close a ring round empty space: the floor must be solid (`out/station_floor.lua`).
  - A medium asteroid costs about six yellow magazines after two damage upgrades; the station eats 52 iron plates a minute: a rocket of iron each 20 minutes.
  - Hands that take from the hold must name what they take. One whose machine is shot away throws the hold overboard.
  - Lost machines leave ghosts only once construction robotics is known. With spares and repair packs aboard it mends itself: 300 white packs in 50 minutes, nothing lost for good.
