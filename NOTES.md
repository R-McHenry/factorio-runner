# Run 29, gleba-start (Spidertron in the kit)

## The start, and what was changed
- `make_kit.py` writes `kickoff_gleba.lua` from the toolkit's own kit. Same kit, set down on Gleba:
  map seed 88 (chosen on bench surfaces), landing at 62,92, `planet-discovery-gleba` granted,
  one crude-oil well at 30.5,120.5 only so that oil-processing's trigger can be met.
- `start.sh [folder]` begins a fresh game. `python challenge/make.py && python challenge/plans.py`
  draws every layout into `out/` and writes the plans; play them in order with
  `fk sim play challenge/sN.plan --fresh --folder .game/main` from the toolkit's root.
- `built/` holds the layouts as they stand in a save (their pole positions are kept from there).
- `make.py` prints BAD for each overlap. Two are meant: the pumpjack on its well, `bp` on a pole taken up first.

## Shown in the real game (saves are lost with the machine)
| save | game time | what stood |
|---|---|---|
| s1 | 0h51m | reactor, smelters, benches, red packs, spider ore trips |
| s2 | 2h46m | green packs, landfill, 4 eggs off the nearest rafts (egg yield differs per play, 3 to 6) |
| s3 | 2h56m | nutrient ring alive, eggs breeding |
| s4 | 3h09m | biochambers (40 egg crafts), bacteria iron, agricultural packs (52 to 82) |
| s5 | 3h31m | jellynut farm (270,-103), yumako farm (147,120), copper bacteria |
| s6 | 4h24m | iron about 3 to 4 ore/s, yumako by belt, rocket fuel in the furnaces, 35 techs |
| s7 | 6h03m | stone mine, plastic, sulfur, advanced circuits, blue packs, 40 techs |

Two raids with the spider on the western nests lost the spider both times; no raid since. Breeding is
off, so the count of biochambers is fixed.

## What was learned (all seen in the game)
- Eggs hatch anywhere after 15 minutes. Egg counts are ordered exactly and leftovers swept into packs.
- Jellynut seeds are the farm's lifeline: they pile up beside the bacteria seeder in an iron chest no
  robot sees; `courier()` takes them out each round. Without that the farm had zero trees in an hour.
- Taking up a full chest (2,300 items) held every robot for 25 minutes and starved the ring.
- Changing a machine's recipe by script destroys what is in it.
- Furnaces fed steel and copper by turns keep one to four iron plates and stop; steel has its own now.
- Rocket fuel from jelly is the furnace fuel that keeps up; one hand of spoilage feeds only two furnaces.

## Next
Stage 8 (second circuit bench, steel, assembler 2s) to the rocket-silo research; stage 9 (`conc`, `yard`,
`lube`, `ee`, `silo`) is drawn, not yet played. Then platform, space science, logistic-system.
