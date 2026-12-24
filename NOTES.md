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
| s8 | 13h25m | rocket silo researched; second circuit bench, steel, assembler 2s |

Stage 9 was then played several times from s8 (see below); the save it ends with is named here when it exists.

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

- Every fruit must be pressed. A plain press gives 1 seed for 50 fruit, exactly what one tree needs; when iron and
  lubricant stood full, fruit rotted unpressed and the farm died within four hours, and the whole base with it.
  `burn` presses what nobody wants and burns the jelly in a heating tower; a second tower burns the ring's rejects.
- 50 robots with one item each were the ceiling: copper ore flown 50 tiles, then plates flown back. `smelt` melts it
  on a belt beside the chambers: copper went from 3,800 to 5,150 plates an hour and robots from 0 to 37 free.
- Requester chests are a fixed number (the kit's; the recipe needs logistic-system). Taking the green and blue benches'
  chests also stopped the cable and pipe makers that shared them, and with those all circuits and engines.
- The last tile of a belt must lie before the last hand that empties it, or one ore there blocks the rot behind it.

## Shown on the bench only (goods or technologies given free; `lua/*_bench.lua`)
- Stage 9 (silo and its workshops) from s7, silo built.
- Stage 10: `p1.plan` with `supply.lua` (one script every half minute: orders broken floor, counts what the platform lacks,
  has robots load the ready rocket, launches it). 12 rockets, 823 space science packs in 90 minutes, no machine lost;
  hub had to hold over 200 iron plates for magazines throughout. `p2.plan`: a landing pad asking for 520 packs got them.
- What had failed before: guns after science, one ordinary hand on the magazine maker, floor in front of the collectors,
  a chunk-filter inside a pasted collector, two or three solar panels.

## Next
Finish stage 9 for real, then `s10.plan`: goods, flights, pad, packs down, logistic-system. `H8`/`H9`/`H10` (hours) are
read by `plans.py`; `H8=11 H9=9` were used.
