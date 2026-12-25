# Run 20: base game, no Space Age

**Seven rockets launched in the real game on one line of saves, each with a satellite: 17h27 (23:54 UTC), 19h42 (00:33), 23h36 (01:00), about 25h00 (01:06), about 26h08 (01:09) about 27h15 (01:12) and about 28h54 (01:17). 7000 space packs came down to the pad at (145,88); none can be used yet, since every technology that takes them stands behind mining-productivity-3 (72% at 27h).** The line: h1630 → `keep` to 18h00 → `last` to 20h00 → `end` to 24h30 → `end2`. Launches on `ring` (17h40, 17h53) belong to a line that was given up.

Branch `run/20-base-game`. Started 24 December 2026, 19:57 UTC. Goal: 100 rocket parts and a launch, then space science, then growth.

## How the start was made base-game
- `mod-list.json` turns elevated-rails, quality, recycler and space-age off. It goes to `.game/main/mods/` before
  `python -m fk sim start --kickoff --folder .game/main`. Same map and same standard kit as every run; kit not adjusted.
- `pack/` is the base game's facts, read with the toolkit's `tools/read_*.py --mods-dir ... --out challenge/pack`.
  The toolkit finds it by a link `fk/facts/data/packs/base-game -> challenge/pack` (`ln -s`, made by hand on a new machine)
  and the environment `FK_PACK=base-game`.

## Rebuild
1. `export PYTHONPATH=$PWD FK_PACK=base-game`, the link above, the mod list above, FK_FACTORIO set.
2. `python challenge/draw4.py` (and later `draw*.py`; the highest number draws all before it): writes `layouts/*.fkp` and `*.hook`.
3. In order: `challenge/play.sh open 200 --fresh`, then `mall`, `science`, `blue`, `grow`, and so on. Each plan ends in a `save`
   the next one starts `from`. When an earlier plan changed, every later one needs `--fresh`.

## Played in the real game (planner, headless 2.1.28)
| save | game time | what stands |
|---|---|---|
| smelting | 0h41 | reactor plant, robots' benches, iron and copper arrays (24 stone furnaces each) |
| mall | 1h18 | bus, green circuits, steel, mall |
| science | 2h03 | red and green packs, 28 labs, second halves of the arrays |
| blue | 2h30 or so | mall's second line, kit's oil field (basic), red circuits, engines, blue packs |
| bluer | 2h58 | 100 blue packs made; about 30 red, 30 green and 10-45 blue a minute |

| grown2 | 5h03 | everything red, green and blue packs open on the way to the rocket |
| ported / advx | 5h09 / 6h45 | roboport maker, 9 more roboports down the east side, bus east, purple and yellow blocks, southern oil (7 wells, 4 refineries) |
| adv | 7h23 | first 21 purple and 33 yellow packs |

Order of plans: open, mall, science, blue, grow, adv (stopped by hand at 6h45 and saved: `fk sim stop`, `fk sim save advx`), adv2,
iron (stopped by hand at 7h37, `fk sim save ironx`), hold, bots. `iron2`, `west`, `west2`, `west3` are a first try that was lost and given up (below).

### The try that was lost (played, 7h37 to 10h20)
The eastern mine ran, its smoke reached nests at (384,-128), (192,-288) and (480,-64), and biters broke it twice (550 entities). Behind it:
home's two iron columns ran out at about 8h20, so the mall made no rounds, no guns, no drills; and the first paste of guns had been refused because the map there was not made yet.
`hold` starts again from 7h37: iron to the head of the bus, rounds and 55 guns first.

### The line that stands (each row is a save the next plan starts from; all of it played)
| plan → save | game time | what it did |
|---|---|---|
| hold → held, westports | 8h28 | iron to the head of the bus, 55 guns, roboport chain to the far west |
| stand → manned | 8h35 | gc2, rc2 |
| war → (hand) warx | 10h12 | military packs, laser-turret researched 9h30, 42 lasers east, others following |
| after → west | 10h33 | western copper mined (900 plates a minute), western lasers |
| after2 → (hand) h12 | 12h04 | east wall x=276 of lasers (lasers3), second belt of western copper into the idle iron array, military packs on coal again |
| on → (hand) h14 | 14h24 | lasers4 south, logistic-system 12h43, benches, 3 more plastic plants, red circuits by robot to the blue packs, 36 MW of coal steam |
| go → (hand) h1630 | 16h29 | rocket-silo researched about 16h20, silo standing at (284,60), 24 solar tiles, 1st satellite made |
| (fly, given up at 17h42) | | silo lost to a raid at 16h45 (it stood outside the wall), 12 steam engines at 17h20, western copper at 17h35 |
| keep → k17, k17h (17h30), k18 ... | from h1630 | the line that stands: `hold1.sh` at once, `hold2.sh` by day, `suploop.sh` beside it; launch 17h27, nests cleared by laser creep, 34 solar tiles, coal drills with speed modules |
| (ring, given up at 18h) → r17h, r17h30 ... | from h1630 | `ring.sh`: lasers at silo, steam plant and western copper first; western iron (-150,80) into the south half of home's second array; purple and yellow paused, all processing units to the silo |

Between saves much was laid by hand into the running game with `challenge/lay.sh LAYER ...` (paste ghosts + hook wires); the order is in the head of `go.px`
and in the git log. For a rebuild from the plans alone, `lay` them in that order when the plan before has ended.

Given up on the way: stand's later saves, `bots`, `bots2` (gun-only defence in the west ran out of rounds, home's grid was cut at 11h);
`after` beyond `west` (a raid came in between x=272, y -10 and 60 at 11h40 and took 1260 entities).

Where things stand: bus rows 25 copper, 29 iron, 33 circuits, 34 steel, 37 red circuits, x 37 to 171. Purple/yellow block (172..262, 16..110), southern oil (172..262, 112..160),
its wells (168..192, 234..244), eastern iron ore (276..303, -68..-42) with smelting at (196..270, -65..-20), labs (115..157, 66..80),
western copper (-428..-384, 194..238), its ore along y 101 and 102 to the home arrays.

## Only drawn so far (not yet played, unless the table above says so)
- `silo2` (a silo inside the wall at 247,86), `lasers6` (some spots on chunks not made), `coalnorth`, `sun24`..`sun34`.

## Lessons
- A small pole needs wood: 11 missing small poles kept `built` waiting and cost two game hours. Medium poles from then on.
- A belt that hops underground straight after a corner loses a lane; `World.path` refuses it.
- Storage chests take anything robots put away: a product chest of that kind needs its filter set, or it fills with what was cleared.
- A roboport must hang on poles within an OLDER port's reach, never on the poles of the block it is to construct.
- A layer's hook wires need the other pole pasted already; `hook LAYER` in a .px runs them again.
- The research queue holds seven: an `on ... repeat 1m when alert no-research` line fills it again.
- `end` in a plan is a time on the game's clock, not from the plan's start.
- With advanced oil and all light oil cracked, a full gas line stops the refineries and starves rocket fuel; three of the four light crackers were taken out.
- `fk paste` over chunks the map has not made is refused whole, and `built` of it is then true at once: run `lua/chunks.lua` first.
- `research` only adds to the end of the queue; `lua/research.lua` sets the queue in order of want.
- The home iron patch (279k) lasts about eight hours at 15 a second with only two mining columns on it; watch it by 6h.
- The toolkit's router does a block of 700 pieces in 5 s; everything since blue is routed, only the bus is drawn by hand.
- The kit's spidertron takes chests' content into its trunk; it is sent away at 30,-50 at second 5.
- Guns alone lose to steady raids; lasers with guns in front hold where they stand, and raids then find the gap: close the whole side.
- `challenge/look.sh SECONDS [REGEX]` is one page on how the game stands (alerts, power, ghosts, machines, output).
- Pasting an old layer again undoes what later layers put on it (a splitter back to a belt): paste the later one after it. It cost the oil's coal for 25 game minutes.
- A rocket needs a satellite in it AND a cargo landing pad on the ground, or it waits for ever with 100 parts made (bench test, 2.1.28, `bench/launch.lua`). The pad gets the 1000 space packs.
- `on ... carry` rules, a hundred of them, cost nine tenths of the game's speed; one `game --file ../lua/supply.lua` rule does the same.
- A splitter whose spare output faces a foreign belt feeds it: copper got onto the red circuits' lane twice and stopped purple and yellow for an hour. `lua/stray.lua`, `lua/where.lua` and `unclog.py` find and clear such lanes.
- Look at the hands: a long-handed inserter gives 72 items a minute. Plastic (one long hand per plant) and rails (one per maker) were held back by just that.
- A chest filled "while the network holds under N" in front of a consumer starves it until N is reached.
- Requesters' asks must cover the robots' round trip (2 minutes here), not one craft.
- An upgrade box that takes one end of an underground belt cuts it (`lua/lone.lua` lists such ends): it stopped the red circuits for 15 game minutes.
- What guns do not cover is lost in time: the silo, the steam plant and the copper's far side each fell once. Guns first, then what costs a thousand steel.
- `challenge/eaters.py SECONDS ITEM...` says who eats an item, per game minute. It showed yellow packs, robots, modules and rails taking what the rocket waited for; `lua/pause.lua on|off RECIPE...` holds them (a logistic condition no network ever meets).
- Building at night costs power: four hundred robots charging took 16 MW, the accumulators ran flat, the coal belt's hands slowed and the boilers went cold. Big pastes by day.
- A mining row wants its belt drawn from the FIRST drill on; drills without one say `waiting_for_space_in_destination`.
- An array's two feeds each carry coal on one lane, ore on the other, from two sides: look at the lanes (`lua/tiles.lua`) before cutting one.
- A requester chest a tile outside the ports' reach waits for ever without an alert (the landing pad's bench, five hours).
- Construction robots die in raids: 330 fell to none in 75 game minutes, and with none left nothing can be repaired or even put into a port. `lua/danger.lua` (run by `suploop.sh`) takes the ghosts and orders out of the west while enemies are there and lays them again after; `lua/supply.lua` puts robots first when fewer than 40 are left.
- Laser creep works: nine to sixteen lasers 19 tiles short of a nest, poles first, guns all at once, clear a cluster of nine nests in half a minute (`creep.sh 16 X,Y`, `lua/creep.lua`, targets from `lua/clusters.lua`).
- Limits found one after the other, each by `eaters.py` and `lack.lua`: one long hand per processing-unit maker (13 → 25 a minute), one long hand of sulfur for all acid, five laser makers instead of two, plates for the battery makers, coal (boilers first at the splitters, speed modules into the coal drills: 433 → 727 a minute), a third cable maker, brick for walls; at 18h50 it is crude oil.

## The `last` line (from k18, 18h00 of keep), real game

- 19h42 (tick ~4,275,000, 00:33 UTC): **second rocket launched with a satellite, 2000 space packs in all.** It stood ten minutes with 100 parts: the landing pad had been lost in a raid without a trace. `lay.sh landing`, the spare pad came by robot, the rocket left at once. Look for the pad before each launch.
- Rocket fuel held the last 24 parts: solid fuel had been paused and light oil went to cracking. Light cracking paused for ten minutes filled the makers; refineries and fuel makers have speed modules now.
- A paste with a pole or substation in it cuts wires that stand: `sunall` once put the whole grid out. Region layers leave them out; `lua/rewire.lua` repairs.
- `lua/safe.lua` holds ghosts near enemies on the neutral force until calm, so robots do not fly into a raid. With it robots went from 14 to over 300.
- Laser creep works against nests with few worms; medium and big worms kill the robots that bring the lasers.

## `end` and `end2` (01:20 UTC is about the last minute of this job), real game

- `last` lost the 44 steel furnaces of the home copper to a north-western raid at 20h18. `end` went back to its 20h00 save, thickened the north-west (`lua/thicken.lua X,Y R N`) and passed that hour whole.
- **Third rocket 23h36 (01:00 UTC). Fourth rocket made at ~24h55 (01:06 UTC) on `end2`.**
- Each rocket showed another brake. In order: rocket fuel (four makers give 8 a minute; `fuel2` adds six by robot), steel for structures (`ldssteel`), copper for the eastern cables (`copperfly`), coal for plastic.
- **Home coal is finished** (7000 left at 24h50 under two drills). Its southern row ran dry at 21h40, and the whole east stood without fuel before I saw why. The north-eastern field (375..408,-165..-130, 4.4 million) is open: `lua/necoal.lua`, `lua/coalrow.lua -147 -156`, drills into chests, robots carry. A belt from there to the eastern trunk (240,-43) and to the steam plant is the next thing to build.
- `end` went dark in the night of 24h45: boilers without fuel, lasers 24 MW, robots 20 MW. `end2` starts at 24h30 with most makers paused by hand (see `sets.sh` for the normal state) and coal flown to the boilers.
- A requester chest or a logistic condition outside robot cover does nothing and says nothing: `lua/port.lua X,Y BOX` finds a place for a roboport.

- Fifth rocket ~26h08 (01:09 UTC), sixth ~27h15 (01:12); seventh ~28h54 (01:17). Its pace: 45 to 70 game minutes a rocket, held by light oil (crude is all used: seven eastern pumpjacks, falling), then plastic, then copper.

### Where it stands and what comes next
1. **Coal by belt** from the north-eastern field to the eastern trunk, the steam plant and the western furnaces. 700 carrier robots fly it now, at 20 MW for the ports, and whatever chest is served last starves (western copper went dark twice).
2. **Oil**: every known field has its pumps. Explore for another, or put productivity modules in refineries, fuel makers and structure makers (they hold speed modules, but crude is the limit, not the machines).
3. **Power**: day 46 MW of sun, 36 MW of steam, 2 to 4 GJ in accumulators; load 45 to 60 MW. 59 solar panels are ghosted.
4. **Science**: finish mining-productivity-3 (purple packs short of electric furnaces), then mining-productivity-4 is the first use for space packs.
5. **Defence**: 474 lasers. Thin spots so far were the north-west (-49,-23), the silo's east side and the north line. The evolution is 0.68; big biters come.
6. Paused by hand on `end2` (undo with `lua/pause.lua off RECIPE`): battery, accumulator, solar-panel, speed-module, repair-pack, utility-science-pack, red/green/blue packs, logistic-robot, light-oil-cracking (two of three), advanced-circuit@W, electronic-circuit@W, pumpjack, flying-robot-frame@E, productivity-module@W.

- Which chest gets the flown coal decides everything: `lua/coalto.lua STEAM WEST TRUNK PLASTIC` shares it out (30 600 300 50 at 28h20, when processors were the brake; `lua/make.lua RECIPE...` shows which maker lacks what).
- `pucircuits`: circuits by robot onto the processors' belt. More makers are paused by hand since 28h20: steel-plate, iron-gear-wheel, engine-unit, rail, iron-stick, transport-belt, inserter, pipe, production-science-pack, electric-furnace, flying-robot-frame.

- 28h54 (tick ~6,240,000, 01:17 UTC): **seventh rocket**. The satellite for the eighth is in the silo, the pad stands, 447 lasers, accumulators full. The base runs with much of science and the mall paused.

- 01:18 UTC: science, rail, steel and gears un-paused again (`lua/pause.lua off ...`), coal shared 100 600 200 200, for the eighth rocket and mining-productivity-3 together.

- 01:19 UTC, 29h20: the makers un-paused at 01:18 are paused again for the eighth rocket (31 of 100 parts, satellite aboard): steel-plate, iron-gear-wheel, iron-stick, rail, all science packs but military, electric-furnace, light-oil-cracking. Coal shared 0 1000 50 100 (steam off: accumulators full, give it 100 again before a second night). Undo with `lua/pause.lua off RECIPE...`. Brakes seen: rocket fuel first, then western copper without coal.
- Last look, 01:20:08 UTC, at 29h24m50s (tick 6353400): seven rockets launched, the eighth at parts 40 of 100 with its satellite aboard, pad standing, 437 lasers, accumulators full. Coal shared 100 800 50 100. Rocket fuel holds the eighth: light oil.
- 01:20:26 UTC: eighth rocket at parts 42. All four eastern refineries wait for crude. Well yields now: 6,-9 20%; 11,-9 20%; 16,-9 20%; 168,239 23%; 173,244 20%; 176,236 51%; 176,241 28%; 186,234 38%; 186,240 28%; 192,238 20%.
- Layers laid by hand on `end`/`end2` (after k20, in this order, all in `draw18.py`): ldssteel, copperfly, fuel2, plasticcoal, steamfuel, coalcross (its three hands at (43..45,51) taken out again), westfuel, eastcoal, pucircuits. Beside them, by Lua: `necoal.lua`, `coalrow.lua " -147" " -156"`, roboports by `port.lua` at (203,56), (248,124), (39,61), (146,110), (306,-74), (248,-24), and (366,-112), lasers by `thicken.lua`. After pasting: `bridge.lua` until it says 0 wires, then `coalto.lua`.
- 01:21:10 UTC: eighth rocket at parts 49; lasers 437 ghosts 17 grids 929 robots 1.
