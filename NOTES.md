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
