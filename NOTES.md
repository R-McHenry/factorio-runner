# Run 29, gleba-start (Spidertron in the kit)

## The start, and what was changed
- `make_kit.py` writes `kickoff_gleba.lua` from the toolkit's own kit. Same kit, set down on Gleba:
  map seed 88 (chosen on bench surfaces), landing at 62,92, `planet-discovery-gleba` granted,
  one crude-oil well at 30.5,120.5 only so that oil-processing's trigger can be met.
- `start.sh [folder]` begins a fresh game. `python challenge/make.py && python challenge/plans.py`
  draws every layout into `out/` and writes the plans; play them in order s1, s2, s3 with
  `fk sim play --fresh`.

## Shown in a real game
- s1 (saved 0h51m): reactor power, smelters, benches, red packs, spider ore trips.
- s2 (saved 2h41m): green packs, landfill researched, fruit fetched, two small rafts killed with
  4 turrets for a few eggs, first pulping line pasted. 18 techs.
- s3 (not reached yet): two biochambers were crafted and placed.
- Seen once: the spider lost after the s2 save point, cause not established.

## Only drawn, never run to success
bioflux, egg breeding, agri packs, ore belts from stromatolite bacteria (`ironline`, `copperline`),
towers, blue science, rocket.

## Next
Start the nutrient ring, breed eggs, save s3.
