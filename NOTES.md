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
| s9 | 23h17m | copper smelter at the chambers, heating towers, concrete, processing units, light structures, electric engines, foundations; rocket silo built from the base's own goods |
| q3 | 26h17m | landing pad, foundations, poles, assemblers, solar energy researched (plan `s10.plan` as it then was; `s10b.plan` goes on from here) |
| s10 | 30h32m | platform `lantern` over Gleba, first 50 space packs on the ground |
| s11 | 31h57m | **logistic-system researched**: 610 space packs made in orbit, 504 of each pack spent |
| s13 | 35h00m | **space-platform-thruster researched** (500 of each pack; requester chests made, blue bench on robots again). The platform `lantern` was left without supply meanwhile and was destroyed at about 35h30m |
| s14 | 39h38m | all goods for a second platform: thruster, chemical plants, 20 guns, collectors, crushers, panels |
| s15a | 50h41m | second platform `lantern` founded out of a bank of 1,000 light structures, 1,000 processors, 1,300 rocket fuel, 9,000 plates |
| s15 | 52h23m | **the ship is in Nauvis' orbit**: engine running 32 minutes after the founding, left Gleba at 84 min with 486 magazines and 1,400 plates, 6.5 minutes on the way, 14 of 14 guns and the hub unharmed, 880 space packs aboard |
| (void) | 53h to 59h | a first round trip and the Vulcanus research. **Does not count:** `supply.lua` launched six rockets from Gleba to the hub while the ship lay at Nauvis, which the scripted launch accepts and the game itself does not. The crossing of s15 is clean (no launch on the way). Replayed from 51h41m with the script mended |
| s16 | 55h18m | clean replay: ship at Nauvis again by 52h30m, 14 guns; it stocked itself to 1,787 magazines from its own ore (9 a minute, no rocket). **planet-discovery-vulcanus researched**, 1,000 of each pack; its 880 space packs had come down before the ship left Gleba |
| s17 | 55h37m | **the ship is over Vulcanus**, 14 of 14 guns, hub unharmed, 983 magazines on arrival. No rocket was launched while it was away (checked in the play's record) |
| s18 | 60h12m | from s16: Vulcanus and straight back to Nauvis; 740 space packs made in that orbit in 1.2 hours; to Gleba and back; **planet-discovery-fulgora researched** (accumulators first) |
| s19 | 61h32m | **the ship over Fulgora**, 14 guns, hub unharmed, 621 magazines on arrival. Six crossings since s16, no gun lost, no rocket launched while it was away |
| s20 | 61h28m | (replay from 61h18m, `s19.plan`) a heating tower set at the reactor (its hand was the wrong way round and fed nothing until 64h; the last uranium cells were burnt by then); A second trip to Fulgora and back cost 9 of 14 guns and a quarter of the hub: that crossing needs more than 1,750 magazines both ways. Play goes on from before it |
| s23 | 63h40m | **production science**: modules, logistics 2, productivity module, railway and the pack itself researched, 75 packs made in the mall (750 rails, 25 electric furnaces, 25 modules), spent on effect-transmission |
| s24 | 64h29m | battery plant on the acid pipe, robot frames, 12 more logistic robots (62 now); the base runs on rocket fuel alone, core held at about 700 degrees by `heatwire.lua` |
| s27 | 67h26m | **utility science**: 150 packs from the mall (50 frames, 100 processors, 150 light structures), spent on robot speed 3; the ship meanwhile stocked itself to 3,342 magazines at Nauvis |
| s28 | 68h44m | **the round**: 760 space packs made at Nauvis, then Fulgora, Gleba (packs down), Nauvis, without a stop for supplies: 14 of 14 guns, hub unharmed. Left with 840 magazines in the guns and 3,171 in the hub, came back with 754 and 395 |
| s29 | 70h28m | landing-pad-unloading-bay researched from those packs |
| s30 | 71h52m | 50 more robots made (112 in all, once `robin.lua` had put the last 32 into a second port); lubricant from the fuel chamber, lent for half an hour |

The flight was replayed five times from q3; what each lacked is under "learned". The last one waited until 750 processing
units and light structures and 600 rocket fuel lay in store, and carried spare collectors and assemblers.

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

- A workshop with a standing order loads two more crafts; the next recipe destroys them (200 processors, 200 engines and
  1,000 concrete once). `mkx()` lays an exact batch in the chest while no hand stands, then sets the hand.
- Rot chests at the seeders hold 6,400 and then stop the iron; `rot.lua` has robots clear the fullest every five minutes.
- An uncapped iron chest between two hands hid 2,400 steel. `bar.lua` limits it.
- Jelly must reach bioflux first: when rocket fuel was allowed to take all of it the ring died within an hour.
- In orbit chunks do not stack: 45 coal chunks filled the hub, no magazine could enter it, the guns ran dry.
  `collect.lua` leaves out a kind the hub holds four of.
- Solar panels need their own technology; collectors and crushers can only be made once a platform exists.

- The base died four times between 33 h and 36 h, always the same way: the yumako seed chest (19,65) was full at 400 seeds, the
  press could not lay its seeds down, so no mash, no bioflux, no nutrients. Surplus seeds now go into the heating towers
  (rules `bu1`, `bu2` in `plans.py`). Since then copper, steel and circuits pile up for the first time.
- Rot in the jellynut lane right before the ring's press stops the press. `feedfix.lua` has robots take up a belt tile with rot
  on it and lay it again, and clears rot out of the jellynut requester.
- The spider carried 7,000 rotten fruit; unloading everything kept the robots from the fresh fruit. It unloads fruit only now.
- A platform must not be left without rockets: with flights held it was gone in about two hours, and a paste on a surface
  that no longer exists ends the play.
- At 39.5 h the whole base went dark: the reactor stops when 50 spent cells lie in it, and nothing took them out. `spent.lua` does, every hour.
- `mkx()` closes its order after a few minutes; with processors eating all copper a batch stayed three guns short for good. Goods first, then rocket parts.
- Red, green and blue packs share chests with the pipe and cable makers: stop a bench by asking for less, not for nothing.
- A crossing between Gleba and Nauvis costs about 800 magazines and 0 to 2 guns. Gleba's orbit costs 25 magazines a minute, Nauvis' none:
  the ship should wait at Nauvis and touch Gleba only to load and unload.
- The hub has 59 slots and chunks do not stack. It jammed twice at Nauvis (886 ice; 30 metal chunks), and a jammed hub
  makes no magazines. `collect.lua` now stops the collectors' hands, lets idle crushers help, and lays ore out of a full hub.
- In these layouts the letter of an inserter is the side it takes FROM. Two were drawn the other way round (tower, battery plant).
- A reading that looks right can have another cause: the tower was warm because the reactor warmed it. Ask what was burnt.
- Whoever stands beside a shared chest starves with it: with the processors' chest switched off the acid stopped, and with it the batteries.
- Fulgora's crossing is the dearest: about 880 magazines one way, and 9 guns lost on a round trip with 1,750. With 60 magazines laid
  in every gun and 3,000 in the hub the round of three planets cost nothing but magazines.

## Shown on the bench only (goods or technologies given free; `lua/*_bench.lua`)
- Stage 9 (silo and its workshops) from s7, silo built.
- Stage 10: `p1.plan` with `supply.lua` (one script every half minute: orders broken floor, counts what the platform lacks,
  has robots load the ready rocket, launches it). 12 rockets, 823 space science packs in 90 minutes, no machine lost;
  hub had to hold over 200 iron plates for magazines throughout. `p2.plan`: a landing pad asking for 520 packs got them.
- What had failed before: guns after science, one ordinary hand on the magazine maker, floor in front of the collectors,
  a chunk-filter inside a pasted collector, two or three solar panels.

- The ship (`p5.plan`, from a copy of s11, goods for the engine and the rockets free): both tanks fill, it leaves by itself once guns,
  magazines and plates are there (`ship.lua go=`), and **it reached Nauvis' orbit in five runs**, each time with most guns lost on the way.
  A medium rock takes about 60 ordinary rounds. What helped, in order: a reserve before the forward guns go up (they fire at
  everything), a slow crossing (`cruise=25`: rocks do no harm at 10 km/s), plates laid straight into the magazine makers,
  the science machine making magazines during the voyage.
  The last run (`arm=700`, 1,500 plates kept, slow crossing) **arrived whole: 14 guns, 241 magazines loaded, 400 in the hub**.

## Next
- All three inner planets have been reached by the ship; none has been landed on. A landing needs hands on the ground: only the spider
  carries robots, and the jellynut farm lives by its rounds. A belt or a robot bridge to the farm (270,-103) would free it.
- More robots (`stage24` shows how: a battery plant and the mall), then robot capacity 2 with 300 production packs (needs about 3,500 stone).
- Agricultural packs again (breeding is off), for carbon fibre and the asteroid technologies.
- To replay from nothing: `replay.sh` holds the chain of plans, saves and settings. It has not been run from end to end in one go
  (about an hour of machine time); each link was played in the real game, some from hourly saves, as its comments say.
