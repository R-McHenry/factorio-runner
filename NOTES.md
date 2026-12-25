# Run 02: sushi

Every production machine eats from a belt that carries many items at once. No belt carries one item for one machine.

## To rebuild everything

`./build.sh` writes every layout into `out/`. Then play the plans in order: `./play.sh o1`, `o2`, `o3`, ... (`play.sh` checks the plan,
plays it `--fresh` on `.game/main`, and prints what matters). Each plan starts from the save the one before it made. `./rings.sh` reads
what lies on each ring and which machines wait.
Checked at the end on a clean clone with `out/` emptied: `build.sh` makes the same pieces for `full1`, station, ship, Fulgora and the guard
as stand in the game. The `*_standing.fkp` files (oil, the two guards, Fulgora with its pipes) were worked out once and are inputs. The plans before o6 and the first
Fulgora plans paste older variants (`core_a`, `m_*`, `fulgora_a` to `_s`): those lie in `out/` in git, so do not empty it before playing them.
What was done by hand between plans is in `BY_HAND.md`. The plans have not been replayed end to end from o1 in one go.

| file | what it is |
|---|---|
| `sushi.py` | the generator: rings, hands with filters, limits, guard, poles, wires |
| `plant.fk`, `make_plant.py` | the kit's reactor, exchangers, turbines |
| `make_core.py` | ring 1: ore to plates, gears, circuits, red and green science, steel, the first mall |
| `make_black.py` | ring 2: coal and stone, lifted onto the other rings |
| `make_blue.py` | ring 3: iron and copper again, engines, red circuits, blue science, the second mall |
| `oil.fk`, `make_oil.py` | pumpjacks, refineries, plastic and sulfur plants (routed by the toolkit) |
| `make_white.py`, `make_rust.py` | ring 4: processing units, structures, the silo, purple and yellow; ring 5: the far iron field |
| `make_north.py`, `make_east.py` | ore lines from two far fields to the blue ring, the sun field; no rings, their ore joins the sushi at a gate |
| `make_guard.py`, `make_guard2.py` | turrets |
| `make_all.py` | all of it as one file, `out/base.fkp`, pasted over itself as it grows |

## How a sushi ring works here

- A closed loop of yellow belt, machines on both outer sides and inside. A hand puts an item on only while there is little of it.
- **Count locally.** The ring is cut into stretches of 7 belts joined by green wire; a hand reads the stretch it drops on. A count of the
  whole ring (the first try) let items bunch into one slug, and the rest of the ring starved.
- **Guard.** One belt reads the whole ring; a constant combinator takes the limit of every item off; a decider passes only the excess
  onto the red wire that all limited hands and drills read. Excess blocks its own maker.
- Every hand has filters. A hand without them picks up the wrong item once and holds it for ever.
- Each eater stands just downstream of its maker: flow past a point is density x 1.875 tiles/s, 15 items/s for the whole belt.
- Never feed a ring before it is closed: the count is wrong and it overfills.
- Drills need `circuit_read_resources=false`, or the ore under them counts as items on the belt.
- Hands that must not deadlock: makers of cable and gears have fast output hands.

## Planets and ships (drawn and tried on free test benches, unless the table below says otherwise)

- `make_station.py`: the station over Nauvis, one sushi ring: chunks, crushers, a furnace and the white-pack maker. Bench: 435 white packs in 30 minutes.
- `make_ship.py`: the freighter, one sushi ring that also carries its own magazines to the guns. Bench (`b9*.plan`): with bullet damage and
  speed at level 4 and 800 magazines in the hold it reaches Fulgora with nothing lost; the way back wants as many again. With level 2 and 400 it was lost.
- `make_fulgora.py`, `fulgora.fk`: ring "gold" on Fulgora, sushi straight out of scrap. Bench (`b8.plan`): 84 electromagnetic packs an hour.
  What is over goes through two voiding recyclers inside the ring. 24 rods and 72 accumulators carry it. A landing pad beside the ring feeds the first machines from cargo.
- Benches are free: goods given, studies given. Nothing of them is in the real run.

## Tried and failed

- A count of the whole ring only: slugs, starvation.
- Robots taking a full belt up to empty it: slow, and it fills every store.
- Taking away the robots' coal before the black ring turned: the furnaces went out.
- **Two counting tiles in one ring:** the guard was wired to the far one, 68 tiles off; the game dropped the wire without a word and the white ring jammed. `wires.py` finds such wires now.
- **A chest as relief for a ring that is fed by mistake** hides the mistake: three chests swallowed 1,400 circuits, 2,700 copper and 1,900 steel before they were full.
- A lane that is quite full does not turn. Lift ten belts out of it (`decon`) and it goes again.
- "Leave some" thresholds are read per stretch: 150 for a ring meant 3 on a stretch, and steel ate the circuits' iron.
- Coal is an item like the others: at a limit of 90 it was gone before the copper furnaces, and eight of nine went out.
- Looking after one item at a time moves the shortage on: circuits, then copper, iron, coal, bricks. `item.sh x X,Y ITEM` shows an item along a ring with its makers and eaters; it found every one of these.
- Saving after `stop.sh` fails (a play takes its own planner down): `again.sh` saves first, then stops.
- Resuming plays from checkpoints after a layout changed: the old layout stood in the game. An hour lost.

- **A gate on one belt:** the copper line's last belt read a single tile, which never holds twelve ore; 1,200 ore flooded two rings. A gate reads seven joined belts, and the ring's guard as well.
- **Relief hands at "one over"** pumped 1,050 structures and all the floor into chests, because makers stop at the same number. They now start at twelve over.
- Collectors of a platform placed before the floor under them never work (`no_path`): floor, then hull, then collectors. `lua/uncatch.lua` takes them back.
- The silo stood half a tile outside a port's logistic reach: nothing came. One more port.
- Home's iron and copper ran dry at hour 24-28 (starting patches are small). `lua/walk.lua` sends the kit's spidertron out to chart; `lua/world.lua` draws what it found.
- Turrets outside every port's reach (x=-171) stay ghosts for ever: `fk alerts` says "out-of-reach".
- A loop's hands all drop on one lane: limits must stay under that lane, not under the belt (the rod loop on Fulgora stood still at 55 of 64).
- Fulgora without rods: lightning takes ports, poles and every robot in the first nights; and a port's charging starves everything else on the same sun.

## What the game did (saves and game time)

See the log at the end; "stands" means built by robots in the played save, "drawn" means a layout exists and nothing more.

| save | game time | what stands |
|---|---|---|
| o1 | 0h25 | the kit's reactor; the core ring closed; red science |
| o2 | 0h39 | the whole core ring: 19 electric drills, 16 furnaces, 6 labs, red and green |
| o3 | 1h05 | steel and poles on the core; the black ring (coal, stone); the blue ring's belts and most of its machines |
| o4 | 3h44 | the blue ring whole, 3 wells, 2 refineries, plastic, sulfur, red circuits; **blue science** made and studied; 127 turrets in stock |
| o5 | 5h35 | steel yields to circuits; 37 studies |
| o5b, o5c | 10h51 | the rust ring (far iron, steel); the core link; six more copper drills; processing units, structures, rocket fuel, batteries on the white ring; **the rocket silo studied** |
| o6now | 14h40 | the silo itself nearly made (waits for concrete); military science; 312 platform floor in stock |
| o7now | 27h | silo at ~16h, first launch 19h40; **station over Nauvis from ~22h: white science**; the north copper line (190 tiles) at 24h40; 17 rockets |
| o8now | 30h20 | turrets round the outer mines; relief for copper ore; thruster studied |
| o9now | 31h05 | **the eastern iron line (16 drills, 430 belts), the sun field (200 panels)**; Fulgora discovered; 117 construction robots |
| o10now | 31h47 | blue ring on fast belts; 490 iron plates, 250 copper plates, 25 red circuits a minute, the best so far; 6,100 white packs, 21 rockets |
| o11-o14now | 33h45 | the southern oil field (7 pumpjacks, 290 tiles of pipe), the coal line from the pit, two more solid-fuel plants and two rocket-fuel makers |
| o15-o18now | 36h50 | the core ring fed from the eastern iron too; the white ring on fast belts; ship hull with collectors, guns, thruster; production and utility packs (120 each) |
| o21now, o22now | 39h07 | a third row on the north copper; 42 rockets, 12,700 white packs; most of Fulgora's cargo in the ship's hold |
| o23 (from o22b) | 40h01 | **played three times.** Raids had killed all construction robots at home while 40 lay in the ship. First try: the spidertron walked into the raid and died, the silo fell. Second: robots flew to the far mines one by one and died. Third, kept: robots down from the ship to the pad, ghosts only near home first (`lua/only.lua`), turrets armed, then the rest: 60 robots, nothing missing at 40h35 |
| o24 (from 42h01) | 43h00 | a raid of thirty over scattered stands: o23's last 25 minutes thrown away, a dense block of turrets round the silo instead |
| o24now | 44h40 | a second drill row on the eastern iron, **the rust ring fed from the east** (its field is dug out), the blue ring's ore limits turned round: iron plates from 360 to **660 a minute**; five southern wells at last joined to their pipe; 52 rockets, the spidertron in the ship's hold |

| o25 (from o25go) | 47h10 | **the freighter reaches Fulgora and the spidertron lands** (real game, no gift); 28 rods, sun, port, pad within the hour; vault taken apart, recycling studied. Played twice: the first start fell back, all three collectors full of ice and carbon, no metal, no oxidizer; the middle one now takes metal only |
| o25now | 53h | Fulgora's ring on scrap: holmium, EM plants, supercapacitors; **the first electromagnetic packs at ~52h15**, about 50 by 53h40; ring makes its own silo (lacks 30 electric engines) |
| o25now | 53h30 | the first freighter stands over Fulgora out of rounds, its guns lost one by one; a **second freighter** complete over Nauvis; 81 rockets; 24,500 white packs; 80 studies |

| o26, o27 | 57h20 | second freighter to Fulgora: **its silo stands, first rocket up with 207 packs**; the ship died on the way home without rounds (that try thrown away, o26start loaded again). Second try turned round at once: **first round trip without a loss** |
| o27now | 60h | Fulgora makes 3.5-5 electromagnetic packs a minute after the voiding leak was closed; Vulcanus, laser studied; home's copper nearly gone (45k) |

| o28home | 62h50 | **691 electromagnetic packs landed on Nauvis**, ship whole; 477 magazines were just enough for the way back (the try before, o27, waited too long in orbit and was thrown away); lightning-collector being studied with them |

| o28home2 | ~66h | **lightning-collector studied**; a second trip landed 375 more electromagnetic packs. The ship came home with 73 of 565 floor tiles and 46 pieces lost, no rounds left |
| after o28home2 | 68h40 | home copper is down to a trickle (about 70 plates a minute from a peak above 250); drills moved under two retired core machines to reach the last ore; rockets go on at about one part a game minute |

### Where it stopped growing, and what comes next

- **Copper ended the run's growth, not science.** The home and north fields are nearly dug out (about 13,000 ore each at 67h). The next field, 8.7M at x -428..-382, y 194..238, lies among about ten nests.
  Whoever plays this again should take a second copper field before the silo, while evolution is low (it is about 0.62 now), as iron was taken in the east.
- One rocket costs about 3,000 copper. A trip to Fulgora (nine rockets) is more than the home fields can give now. Fulgora holds 1,276 processing units, 400 structures and 1,500 magazines (67h):
  flown home they stand in for copper.
- Fulgora's island scrap is nearly gone too (about 50,000 under the ring's own parts). The 46.8M field lies across deep oil: elevated rail or a second base.
- Next step in order: freighter to Vulcanus (studied, not yet visited), its copper and tungsten; then copper home by rocket.

## The trip that works (o28, by hand; the words are in the commit history and here)

1. Over Nauvis: `lua/ask.lua name=ship2 firearm-magazine:900`, leave with 700 or more. Save.
2. `lua/unask.lua name=ship2`; `lua/askmin.lua name=ship2 from=fulgora electromagnetic-science-pack:2000:300`; `platform.lua go name=ship2 to=fulgora` (9 minutes, about 360 rounds).
3. Fulgora's silo has a rocket waiting and fifty parts more: packs come up in four minutes. Then at once `askmin ... firearm-magazine:1200:100`: two rockets of Fulgora's own rounds.
4. The moment the second is in the hold: `unask`, `go ... to=nauvis` (about 400 rounds). The pad's wish takes the packs down.

## Fulgora: what the ground taught after landing (real game)

- **The great leak.** A limited hand looks at its own stretch, so a maker lays one more piece wherever its stretch has none; the voiding recyclers took everything
  over the ring's limit, with the same threshold. Between them they made and ate 889 supercapacitors, 1,440 superconductors, 1,360 accumulators, 364 recyclers:
  205 packs in five hours, then 3.5 a minute once voiders start only five above the limit (a second decider) and makers that were done (rods, plants,
  recyclers, the silo) were taken down.
- The full-ring gate had never worked: signal-T is the count *less all limits*, so "< 430" was always true. It jammed at 1,050 of 1,056 the day the voiders
  let go. Now "< 720 less the limits". `lua/lift.lua` takes a row of ring belts up with what lies on them; pasting again starts it.
- Robots with full hands and no room in the storage chests hang in the air and the whole site stands still. The spidertron's own robots also take
  deconstructed drills into its trunk; then only it can place them.
- A platform's wish can carry its own payload (`minimum_delivery_count`, `lua/askmin.lua`): without it the silo waits for a full ton.
- In orbit over Fulgora thirteen guns burn 20 rounds and more a minute beyond what the ship makes; a flight takes about 200 piercing or 350 plain rounds.

- The routed oil pump was refused without a word that mattered ("1 piece the game refuses"): cliffs. No heavy oil, so no fuel, no electrolyte, for five hours.
  `lua/pumpat.lua` lists where a pump may stand; it now stands at (-211,2) and crosses under the light-oil run.
- The scrap under the ring was gone after 25,000 pieces: eleven of fourteen drills dry at hour 52. `far()` in `make_fulgora.py`: five recyclers mouth to mouth with
  one belt, three drills each, on the 108k field 25 tiles north-east; what they give (never scrap) joins the ring at a gate. The 46.8M field at (-50,-110) lies
  across deep oil.
- `fk paste` of `ship.fkp` lays floor into the collectors' mouths and then drops the collectors in silence. `lua/untile.lua`, then `lua/ghc3.lua`.
- Rockets eat every processing unit, so utility packs stop: never leave a study that needs them at the head of the queue (hours lost at damage-7).
- PU makers saw too few circuits: a limit is a density, and density x belt speed is what passes a hand. 100 circuits on 624 slots is 72 a minute; at 220 the makers were full.

## Fulgora: rehearsals on copies of the real save

- Benches `b10` (all free) and `f1`, `f2`, `f3` (a copy of the real save, the cargo still missing given free). They are not the real run.
- Each save has its own Fulgora: the ground of one bench is worth nothing in another game. `read_fulgora.py` read the real one out of a copy that had been
  there; the site is scrap at (-194,-20), sea just south, no cliffs; everything is pasted at @-204,-110.
- What the rehearsals found, one landing each: collectors blocked by floor ghosts (ship fell back); the spider throws its robots into its trash unless
  `trash unrequested=no` comes before it empties the pod; a paste over the landing pad wipes its wishes unless they are in the design; recycling is
  only studied by taking a vault apart: the spider walks to (-45,-90) over the shallows, robots mine it, one minute.
- Lightning takes about a panel a minute until the first rods stand.
- What works (`f6`, `f7`): no port at first. The spider's own robots build pad, 20 panels and the rod loop out of its trunk; `lua/pick.lua` has them take up
  the full rod chest, so the rods come into the trunk; nine rods stand after five minutes, 28 after twenty, nothing lost. Then ports, south sun, the vault,
  the ring with its two voiders and one digger first (three diggers and no voider: 230 gears, a full stop), then the rest, last the maker of the silo.
- In `f7` the ring made its own rocket silo out of scrap (200 electric engines came from home) and 300 holmium plates in two and a half hours.

## Found by looking twice

- East and west pumpjacks have their mouth at (2,1) and (-2,-1) here. `waiting_for_space` with 500 crude inside and an empty pipe before it means: not joined.
- "Drills wait for space, furnaces have no ore" is a limit on the ring, not a shortage: iron ore was held at 170 for a belt with eighteen iron furnaces.

## Defence, learned late

- Turrets built without rounds are only targets. `lua/arm.lua` right after every paste, and near stands before far ones.
- Robots serve every ghost in the net, however far, one by one, through whatever stands between. Take far ghosts back until there are fifty robots.
- `see.sh` shows robots, enemies, ghosts and dry turrets; look at it more often than at the science.
