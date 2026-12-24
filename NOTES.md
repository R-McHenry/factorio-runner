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
p38 (third version; two tries before it had no power for the ports) saves s38a at 80h15, runs to 91h20 -> s39a; p39 from s39a, open-ended (saves s39b, s39c).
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
- Coal carried 350 tiles by robots took every robot home had, and light frames, circuits and packs stopped with it.
