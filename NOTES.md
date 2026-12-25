# Run 16: no biters

The point of this run: an economy with nothing to defend. Same ground and kit as the standard map; no nests, no guns on the ground, so all
effort goes into growth and into going far (silo, space, planets).

## Start, and what was changed
- `python challenge/start.py .game/main`: standard map and seed, `enemy-base` size 0. Checked in the game: 0 enemies.
- Vulcanus was made without territories and worms (`lua/noenemies.lua planet=vulcanus radius=10`, the game's own no-enemies mode), to match.
- `python challenge/build.py` draws every layout into `out/` and expands `plans/*.plan` into `challenge/*.plan` (shorthand `swap R4 W job_x`).
  `python challenge/vulcan.py` draws the Vulcanus works (`out/v_*.fkp`).
  `python challenge/fulgora.py` draws the Fulgora works (`out/f_*.fkp`).
- Items made by script in the real run: none. Scripts only press what a player's screen has (requests, wires, launches, schedules, ghosts).

## How to rebuild: the plans in order, each from the save of the one before
Play a plan (`python -m fk sim play --fresh challenge/pNN.plan --folder .game/main`), stop it at the time given, `python -m fk sim save NAME`.
p01..p07 end themselves; p08 s08a; p09 s08 (13h57); p10 stop 15h44 -> s10b; p11 stop 16h16 -> s11a; p12 stop 20h50 -> s12;
p13 stop 24h50 -> s13dark; p14 ends 25h20 -> s14a; p15 stop 25h55 -> s15a; p16 stop 26h08 -> s16a; p17 stop 26h36 -> s17a;
p18 stop 27h47 -> s18a; p19 stop 28h31 -> s19a; p20 stop 35h40 -> s20a; p21 stop 37h10 -> s21a; p22 stop 37h32 -> s22a;
p23 stop 42h15 -> s23a (by hand in it: lua/ask.lua with the kit list, shipmags.lua keep=1500, shipfix.lua, shipcarbon.lua go=1 then cap=1200,
shipmags.lua keep=1000); p24 stop 43h02 -> s24x; p24b and p24c are the lost flight (kept to read); p25 from s24x.
p25 -> s25arr (over Vulcanus); p26 from s25arr saves s26rocks; p27 from s26rocks saves s27base, stop 46h10 -> s27dark; p28 stop 48h03 -> s28a;
p29 stop 49h30 -> s29a; p30 stop 53h19 -> s30a; p31 saves s31acid, stop 56h18 -> s31b; p32 stop 57h47 -> s32a; p33 (its first flight was lost and
rewound) stop 63h33 -> s33a; p34 stop 67h09 -> s34a; p35 stop 70h35 -> s35b; p36 stop 78h43 -> s36a; p37 saves s37land, stop 79h40 -> s37a;
p38 (third version; two tries before it had no power for the ports) saves s38a at 80h15, runs to 91h20 -> s39a; p39 from s39a saves s39b, s39c, s39d (100.7h);
p40 from s39d saves s40a, s40b, s40c (102.7h); p41 from s40c, stopped about 107h -> s42a; p42 from s42a saves s42b, s42c, stopped 111h30 -> s43a;
p43 from s43a, open-ended: the last keeper (the captain that flies the ship, the research queue, robots into ports, modules).
From p32 on much is done by hand on the running game: `fk paste out/GROUP.fkp @0,0 --sim ghosts [on fulgora]` of each group as its parts are in
stock (order: build10.py and fulgora.py top to bottom), shop swaps (`swap` shorthand), ask.lua lists for the ship, cap.lua, mods.lua, labq.lua.
Fulgora's order: f_mall, f_boot, f_rods, f_base, f_acc, f_polemaker, f_pad, f_drill1-4, f_rec1-5, f_sol, f_oil, f_empmaker, f_el, f_pk, f_sp, f_sc,
the silo (its maker, chest + one machine, was taken down after one silo), f_mall2, f_steam, f_rf, f_void1-5, f_drill5-12, f_acc2.
By hand in p07: the silo pasted again with `use_transitional_requests`, two carries of concrete.

## What the real game did (game hours)
- 0-10h51: mall, smelters, red/green/blue packs, advanced oil, rocket silo, first rocket; the station platform stands.
- by 13h57: white packs made in space and landing at home; west iron field.
- by 20h50: the ship (10 guns, 2 thrusters, its own fuel, oxidizer and magazines) complete over Nauvis.
- about 22h-24h50: BLACKOUT. The kit's reactor had burnt 92 of its 100 cells; nothing else made power. The spider, with its own reactor,
  fetched the last 8 cells; then a coal steam plant (12 boilers, 6 turbines of the kit, 12 engines, 21 MW) was built and started with rocket fuel.
- 29h: south-east oil field (8 wells, a pipe of 400 cells) flows; oil is no longer the limit.
- by 29h: planet-discovery-vulcanus, -gleba, -fulgora researched. 37h: every technology open to red+green+blue+white is done.
- 42h: utility packs made at home.
- 43h24: first departure lost 12 panels and 5 guns: full tanks make the ship fly the whole way in under two minutes, faster than the guns can clear.
  REWOUND to 43h02 (s24x) after bench flights: a pump in the fuel line, wired to the hub's speed signal, holds 60-68 km/s; arrives whole.

- 47-56h: landed on Vulcanus by spider and pods; big drills, foundries; acid from three pumpjacks. First metallurgic packs at 56.6h; 925 made, 705 sent home
  from a silo built there (65.7h). Carbon is the limit there: it comes by ship, 1,000 a trip = 333 packs.
- p33's first flight shot itself empty with 7 guns and was rewound to 57h47; piercing rounds and 10 guns since.
- 78.9h: landed on Fulgora. Two ports, 14 panels, 51 accumulators, rods; 83.2h holmium plates; 84h first EM plant; 85h first electromagnetic packs;
  86h rocket silo built out of scrap; 91h first 429 EM packs up, home at 92h. 1,045 made by 93.5h.
- 92h: that flight home left with 204 plain magazines and lost 5 guns, a tank and panels; the packs arrived. NOT rewound; the ship is repairing itself over Nauvis.
- 100.7h: the ship ran dry of magazines over Fulgora (its electric furnace had gone, so no iron from chunks). REWOUND to s39d.
- 103h: I had switched the boilers' chest to coal by robots, too slow a fuel for two hands: BLACKOUT. REWOUND to s40c (102.7h).
- 94-112h: eastern coal belt, a second steam plant in the east (18 MW), north iron (24 drills, 24 electric furnaces), eastern copper, blue and yellow
  pack cells fed by robots, 22 ports; on Fulgora twelve drills, five recyclers, voids, a third port, steam, rocket fuel, 39 more accumulators.
- 112h: since then `lua/captain.lua` flies the ship home -> Vulcanus -> home -> Fulgora without a hand on it.
- 116h: a branch of the coal belt (boilcoal) feeds the home boilers; 130h: two refineries of coal liquefaction with crackers (liq) run.
  Some pipes were laid wrong the first time and oil had got into them: two pipes were flushed by script, as the pipe's own flush button does.
- 126h: every store at home full (12,000 plates, 4,000 steel, 4,000 advanced circuits, 5,000 each of red, green, blue, yellow packs by 131h). What the labs
  waited for then: purple and grey packs (no stone: the near patch dug out under its drills) and Vulcanus's.
- 131h: six drills on what is left of the near stone (stone3); 132h: nine drills and six furnaces on the western stone (stw, stw2).
- 132h: 48 technologies left of the frontier: 31,500 blue, 25,000 yellow, 20,200 grey, 10,250 Fulgora, 7,500 purple, 6,000 Vulcanus packs of work.
- 134h: uranium outpost at 424,104 (four ports, big poles, a drill with acid out of barrels): uranium-processing, then nuclear-power, kovarex and the rest without grey or purple.
- 136.4h: near-blackout: my own stone drills had cut the coal branch to the home boilers; mended. 141.9h: BLACKOUT for some minutes (52 MW asked of 59, then the hands
  stopped). Not rewound: robots carried rocket fuel straight into the boilers (`lua/fuelup.lua`), and 52 MW stood within seconds. captain.lua does that by itself now.
- 137h: second row on the eastern coal (coal6), joined by a splitter; 142h: four more boilers, eight engines in the east (steame2).
- 142h: twelve more makers of advanced circuits (adv3), cables (cab3), productivity modules in pack, circuit, frame and plastic makers.
- 144.4h: the ship took the spider from Fulgora to GLEBA (247,-228): iron and copper stromatolite, yumako and jellystem mined: agriculture, heating-tower, yumako,
  jellynut. 146.7h: an assembler and five panels there made nutrients out of the spoiled fruit: biochamber. Next there would be artificial-soil (500 nutrients).
- 146h: the middle of the eastern copper gets drills (cu6): the old rows had dug out 21 of 37 places. Dead drills taken up.
- 146.8h: the great western stone (1.3M at -240,-215): four more ports, fourteen drills, seven furnaces (stwp, stw3).
- Gleba: its eggs come only from nests' loot, and a map without enemies has no nests. So no agricultural packs, no Aquilo, nothing behind them.
  The frontier of this run is every technology open without those: 123 left at 91h, about 50,000 red packs of work.

## Benches (free games, `bench/`), what they showed
- station 2,735 white packs in 2.4 h; ship to Vulcanus at 68 km/s: full hull, 10 guns, 12 panels, 640 magazines used, then about 15 a minute in orbit there.
- Vulcanus chain, v -> v2 -> v3 -> v4: calcite post, volcanic rocks (221-270 tungsten ore), works, first foundry, first big drill at about 1h20,
  12,000 tungsten ore and 210 tungsten plate by 3h20 with 400 carbon. The packs themselves had not been made on a bench yet.

## What went wrong and what it taught
- "built" is not "running": look at power first (`lua/health.lua` shows every machine by recipe and state, and the network's MW).
- A limit on the whole stock starves a local chest: the north furnaces' hands stopped at 4,000 copper in stock while the chests beside the circuit lines were empty.
- A platform's hold that is full neither takes rockets nor says so. Chunks take a slot each.
- Things that wait for each other: the port that serves the circuit lines needed circuits. Lending the kit's first port broke the ring.
- A spider's robots will not carry robots into a port; an asking chest and a hand do it.
- `fk sim play` resumes from checkpoints: a changed drawing with an unchanged plan needs `--fresh`.
- Fulgora: ten steel chests of storage fill in 6 game hours, then every recycler stops. Surplus must be recycled to nothing (f_void*).
- Fulgora's orbit costs about 12 piercing rounds a minute, the flight home 320. Do not wait there with less than 1,000.
- A hand's logistic condition is copied with a shop swap: the pole maker's hand watched the circuits' stock, and poles were made only when circuits ran out.
- One lane of a belt is half a belt: a side-loaded join filled one lane of the iron main until the dead belt above it was taken away.
- A paste can cut copper wires between standing poles and split the network: `lua/rewire.lua` after every paste.
- A plan's `end` stops the clock without a word: p38 stood still at 91h20 until I looked. `end +9000m`.
- Pipes drawn by a path finder may come back over their own cell: check that every dive has a partner before pasting (it cost me an hour of game).
- A drill's chest outside every port's reach fills and says only "waiting for space": check the network of each chest (it hid 7,200 stone and 14,400 bricks).
- Drills die quietly when their own spot is dug out though the field is full: look at the count of `no_minable_resources`.
- After a blackout empty boilers cannot refill themselves: the hands are electric. Fuel by robots, or burner hands, or a save.
- What stands idle is the clue: robots all idle and stores full meant three pack types were missing, not materials.
- Coal carried 350 tiles by robots took every robot home had, and light frames, circuits and packs stopped with it.
