# Run 04: no logistic bots

**The point:** nothing in the base moves by logistic robot, not even at the start. Belts carry; construction robots build, and
where something is needed once (a reactor's cells, a workshop's ingredients) they carry it as an *item request* (what a player does by
clicking items into a machine from the map). No requester chest is ever placed: the kit's ten lie in the store. The kit's 50 logistic
robots sit in the first roboport and have never had an order.

Standard map and kit (seed of the toolkit's kickoff, 2.1.28, Space Age, biters on). Everything is ghosts, deconstruction orders, item requests,
recipes and research. No item is made by script. No bench game has given the run anything: `.game/bench` was used to read the ground and, with free items, to try out the space station (`ship.py`) before it is built for real.

## Where the run ends
**50:13:12 of game time (save c03n4, scripts to `boot98`, then `on.py`).** Head of the queue: inserter-capacity-bonus-2 at 82%. Standing there: rocket silo, reactor (its cells are used up; coal carries the load), 21 labs, 182 gun turrets,
thirty of them the new block in the west, 90 technologies, the eastern iron field delivering; in store 9834 iron plates and 560 magazines. In orbit: the station Alder (232 tiles)
and the ship Magpie (444 tiles), which has been to Vulcanus, Gleba and Fulgora and back. Logistic robots flying: 0. Requester and buffer chests: 0.
Some 160 things of the drawing are still missing, most of them guns and parts of the iron field; raids go on and are being held, not ended.
No later script than the last one named here has been judged.

**How it was held (`boot90`, `boot91`):** from 47:42, thirty guns in the open west at (-34..-4, 4..51), finished by 47:48, then the four
roboports, then the iron field. The base had only two lasers on that whole side, with some 80 biters and spitters camped 100 tiles off. With the block in place
the raids from 48:03 to 49:40 cost guns and belts, and neither the silo nor the reactor.

The older line b84n5 is a stopping point, not a safe base. All six continuations played from 47:58 to 48:08 lost to a raid from the west, which arrives at (0-30, 30-60)
at about 48:06: `boot84` (power gone 48:12), `boot85` (forty guns, western ones first: power gone about 48:23), `boot86` (packs only: power gone about 48:12) `boot87` (reactor lost 48:10) and `boot88` (iron field off again at 47:58: silo gone by 48:04, power by 48:17); `boot89` from 47:58 lost its power at 48:15.
The one calm line was `boot83`, where the iron field never came back: silo and 177 guns stood at 48:16, but without iron and with 85 technologies.
Evolution is 0.62 and the guns fire plain magazines. No landing was made on any planet: it needs a player or a landing pad.

## What comes next
1. The west now has guns with plain rounds: give them piercing rounds in bulk, then lasers. Batteries were always the brake on lasers.
2. Benches beside the plates for everything (31-42, 30-44), and faster ones; the old workshop at (130-160, 54-66) only for what needs fluids.
3. Research stood still from 49:01 to 49:28: braking force 1 (30%) wants blue packs, there are none, and it stood at the head of the queue. Red and green packs did reach the labs. With studies of red and green only in front (`boot96`), fluid wagon and automated rail came in within seven minutes. Next: blue packs again, then quality module, efficiency module 2; utility packs from the 980 low density structures in store.
4. The Magpie needs about 1,400 rounds and 400 plates before it flies again (138 rounds were left at 45:58).
5. Uranium: the kit's cells are used up, so the reactor is cold until there is a mine.

## How it is built
- `fac.py`: a drawing library of its own (tiles, a belt router and a pipe router by A*, greedy poles). Pure drawing.
- `base.py`: the base, one function a stage, always drawn in the same order, so a stage can be routed round what stands.
- `game.py`: the game by RCON: ghosts, orders, requests, stock, flow. Time only moves when a script asks for it.
- `bench.py`: the workshop (assemblers fed by item requests), `raise_stage` (make what is missing, order, wait), `Study` (research list).
- `raid.py` (nests by blocks of guns), `dark.py` (poles for what has no power), `launch.py` (silo and cargo), `ship.py` (station and ship).
- `boot*.py`: the play itself, in order: `boot boot1 boot2 boot3 boot4 ...`; each loads nothing and saves a state (`b1`..).
- Rebuild: `python -m fk sim start --kickoff --folder .game/main`, then the boot scripts in order; each reads parts of earlier ones, so keep them all. From hour 32 the kept line is boot36, 41, 45, 44, 46, 47, 56, 57, 52 (vulcanus), 58, 59, 60, 63, 52 (gleba), 65, 69, 70, 72, 52 (fulgora), 76 (to its save at 46:32, set aside as b76m), 80, 81, 82 (to its third save, 47:42), 90 (to its save b90a), 91, 92, 93, 94, 95, 96, 97, 98. Scripts with other numbers were tried and dropped. The game is not repeatable to the tick: a replay needs the same looking and reloading. About four minutes of real time to blue science.
- `data/`: the ground (from a survey), recipes, technologies, sizes, read from the game.

## What stands (played, in the real run)
| game time | what |
|---|---|
| 0:06 | reactor warm, 100 cells carried once into an iron chest, fuelled by a hand under 650 degrees |
| 0:20 | automation, from burner pits and a workshop of three assemblers |
| 0:33 | first belt-fed iron row, then copper |
| 2:53 | red and green science by belt, 20 labs. (Two hours of it went on waits that could never come true, replayed since.) |
| 3:26 | second iron row, 23 plates a second in all |
| 3:40 | steel, bricks |
| 3:54 | oil |
| 4:21 | blue science, 26 a minute |
| 5:25 | ring of 25 stands of four gun turrets (a first go without it lost the reactor and five ports at 4:46; reloaded from 4:21) |
| 6:33 | new roboports from red circuits: iron rows, south, south-east, rocket works |
| 7:58 | rocket silo researched |
| 8:06 | advanced oil, cracking, lubricant, solid and rocket fuel; the wet workshop (concrete, electric engines) |
| 8:24 | rocket works in the east: 4 machines of low density structure, 3 of processing units, acid |
| 10:05 | western stands, batteries |
| 10:52 | 160 military packs from the workshop |
| 11:29 | first blocks of guns at the nests by the north-east iron (one spawner of seven dead) |
| 12:56 | the rocket silo stands |
| 15:19 | the nests by the north-east iron are gone (blocks of 24 to 28 guns, `raid.py`; the first tries with small blocks lost some 700 turrets) |
| 16:00 | north-east ore runs home over 250 cells of belt, 960 a minute now |
| 18:47 | **platform "Alder" founded over Nauvis**; six cargo rockets more by 19:38, each loaded by construction robots through item requests on the silo's cargo |
| 19:48 | **white science made in orbit**, 64 packs aboard |
| 20:41 | second workshop, sixteen benches off the bus's east end |
| 22:46 | the south was broken into (24 furnaces, 6 labs, 21 guns, the poles of two ports); mended in five minutes of game |
| 22:46 | the kit's 50 logistic robots taken out of the first port: none was ever used, none is in a port now |
| 27:43 | northern copper field: ore home over 200 cells; for a while the north was a robot network of its own, fed over one long hand |
| 29:49 | first laser turrets: the nests by the copper, which 200 guns had not dented, gone in one minute by 12 lasers |
| 30:25 | the southern nests (11) swept by lasers in two and a half minutes |
| 30:35 | cargo landing pad; **1,600 white packs down from Alder** (4,800 lay aboard) |
| ~30:55 | **thrusters researched** (500 of each pack, white among them) |
| 31:01 | **second platform, "Magpie", founded**: it becomes the ship |
| 32:25 | steam plant on surplus gas (chemical plant, solid fuel, belt, 7 boilers, 14 engines, 12.6 MW): the reactor's cells were nearly gone |
| 33:58 | first rocket of floor up to Magpie, eight more to come |
| 34:31-35:20 | 128 lasers; coal plant (13 boilers) with an island grid that starts it again after a brownout; several lines from here were lost and reloaded |
| 36:00-36:19 | the nest beside the coal plant destroyed by 36 lasers massed, then stepping forward (`boot46`, `boot47`) |
| 36:25 | **planet-discovery-vulcanus** researched (the labs had only wanted white packs) |
| 37:11 | **the ship Magpie complete**: 444 tiles, nine guns, two thrusters, seven panels, a dozen rockets, all cargo hand-carried by construction robots (`boot56`) |
| 37:54 | **planet-discovery-fulgora** researched; the base whole, one loss in half an hour |
| 38:28-38:33 | **the Magpie flies to Vulcanus and back**: 1,500 rounds at departure, 1,074 over Vulcanus, 413 on return; 28 of 446 floor tiles and a flank with two guns lost (`boot52`, save b52) |
| 38:40-39:30 | 30 new robots; the eastern iron field rebuilt, 1,000 ore a minute again; plastic and blue science running (`boot58`) |
| 40:33 | **planet-discovery-gleba** researched: Vulcanus, Fulgora and Gleba are all open |
| 41:10-42:07 | the network joined again by two new ports; about 20 things lost in the hour, nothing missing |
| 42:07-42:13 | **the Magpie flies to Gleba and back**: 1,500 rounds and 400 plates at departure, 996 over Gleba, 538 on return; 273 of 446 floor tiles left (`boot52.py gleba,nauvis`, save b64). A first try with 1,386 rounds and no plates was lost on the way home and taken back |
| 42:20-45:50 | the ship mended (174 tiles, eight guns, seven panels: seven rockets). The rocket works' belts ran bare, so steel, green and red circuits went into its benches by hand (`boot65`, `works()`) |
| 45:51-45:58 | **the Magpie flies to Fulgora and back**: 1,443 rounds at departure, 881 over Fulgora, 138 on return, 444 of 446 floor tiles left (save b73). All three inner planets visited and left again |
| 46:32-46:53 | with the iron field on, eleven studies and more: utility science, productivity module, railway, production science, speed module, bulk inserter, circuit network, explosives, toolbelt, gate, lamp, heavy armour (`boot80` = `boot78` run again, saves b80n1-n14). The first run of this stretch (`boot78`) lost the silo at 47:20 and was dropped; `boot79` lost turbines and was dropped too |
| 46:53-47:15 | 83 technologies, silo, reactor and 21 labs whole; but the labs stood still for want of green packs and the workshop made nothing (reason below) |
| 47:20-47:35 | **a second workshop of nine plain benches beside the iron chests** at (31-42, 30-44) (`boot81`, `boot82`): 150 magazines in three minutes, where the old one made none; red and green packs from it, carried to the labs by construction robots |
| 47:42 | automobilism (`boot82`) |
| 47:42-47:48 | thirty guns in the west, from the new benches (`boot90`; `boot89` tried the same from 47:58 and was too late) |
| 47:50-48:00 | **four roboports rebuilt and the eastern iron field back** (first in `boot84`, kept in `boot91`): iron plates in store from 660 to 7,700 by 48:22 |
| 48:03-49:01 | stronger explosives 1, modular armour, inserter capacity bonus 1, advanced combinators (`boot91` to `boot93`) |
| 49:28-49:55 | fluid wagon, automated rail, quality module: 91 technologies (`boot96` to `boot98`, `on.py`) |

The run goes back to a save whenever a play fails (about a dozen times by now, mostly around the copper field and its nests): the clock is that of the line that was kept.

## Drawn or tried only, not in the real run
- `ship.py ship()`: 508 floor tiles, 9 guns, 2 thrusters, fuel and rounds made aboard. On the free bench (items by script there) it flew Nauvis to Vulcanus in 140 s unhurt,
  526 magazines of 1,000 spent. (The slim form of this ship was then built in the real run and flew, see the table.) It cannot stay: the orbit of Vulcanus costs 30 magazines a minute and it makes 9. Two bench ships that waited there were torn apart on
  the way home. So: a full hold, there and straight back. A rocket of 1,000 iron plates is worth 250 magazines aboard, a rocket of magazines only 100.

## What went wrong, and what it was
- A platform refuses the floor tile that would close a ring round empty space, for ever and without a word: `Deck.solid` fills the holes.
- Underground pipes do not join under empty space: `Deck.roof` lays floor over every pair.
- Home's copper ran out near 23:00 and circuits, packs and rocket parts stopped with it; the next field is 170 cells north.
- The southern raid (22:04 to 24:05) cost some 40 robots and won 4 of 15 nests: its two ports had lost their power, then its robots flew over the nests.
- The spider's robots take things apart too and keep what they take: its trunk is a network of its own. The stock is read from the roboports' network only.
- Refineries cannot be made before a pumpjack has pumped (a trigger technology); the workshop now asks which recipes are known.
- A splitter cannot be ordered over a belt: the belt goes first, then the splitter.
- Provider chests need red circuits. Until then plain iron chests, which robots empty on request (`PULL`).
- Two roboports 52 apart are two networks. New ports need blue science, so the port at the iron rows moved east.
- A study without its packs at the head of the queue stops every lab: `Study` only takes what the packs in hand allow.
- **Magazines ran out at about 9:20** and 37 turrets stood empty: 120 turrets and part of the works were lost. Three benches now do nothing but rounds, gears and spare
  turrets (`Watch` in `bench.py`), and every minute of the game each turret under six rounds gets ten.
- Red circuits drained into a chest and blue science starved for an hour: chests on a belt need a bar.
- A chest outside every port's 25 cells of logistic range does not exist for the robots, though they built it: 60 electric engines lay unseen for an hour.
- Home's iron ore is nearly gone at hour 11 (53,000 left of 279,000).
- Firearm rounds against medium biters do next to nothing (armour takes 4 of each hit). Evolution 0.45 was the moment to change to lasers (`lasers.py`: four round a small
  pole, the wire laid and checked before the turrets). 12 copper and 20 circuits each, no rounds to carry.
- **Robots fly straight.** A chest in the east and a site in the north meant every trip crossed the nests: some 240 robots died before that was understood. A separate network
  behind the danger, fed by one inserter across the border, cured it.
- Robots with felled wood and no storage chest in their network hang in the air for ever.
- A small pole takes five wires. A line begun at a full pole joins nothing and says nothing.

- **A bench smashed in mid-job stalled the whole workshop** for ten game minutes each time, because the count it waited for began again at zero. Every plan of hours 32 to 36 ran at a third of its speed. Finding it took one look at the benches every 20 seconds.
- **The silo now loads itself beside the workshop** (`Auto` in `boot49.py`): a rocket every six minutes or so, where one after the other took 25.
- **One roboport at (92,-14) joined the two halves of the network.** Each time it fell the base fell with it. Lasers before it and three spare ports in the store: from 37:10 to 38:10 hardly a loss.
- One offshore pump at the lake waters every boiler. It had no turret near it and cost a blackout.
- Belts of the dead eastern iron field took all robots on trips of 200 tiles. The field is no longer repaired.
- Tile ghosts of an older, wider ship plan ate the foundation sent for the new one: ghosts of a dropped plan must go first.
- A plain inserter feeds a round maker 0.8 plates a second, 12 rounds a minute; a fast one nearly three times that. First flight (38:15, another line): 900 rounds, half the ship lost on the way home. A full hub also stops the maker, for want of a free slot.
- Bench flights (`.game/bench`, free items): the seven-panel ship makes Vulcanus and back whole with 1,500 rounds; the wide ship made Gleba and back; Fulgora and back cost a third of the ship. Ships that wait over Vulcanus are lost.

- **Firearm rounds fell off the repair loop's list** (`boot65`) and every gun ran dry within half an hour: the silo went (44:55, line given up). Rounds belong in every loop, first.
- The eastern iron field is both the base's bread and its burden. With it off the base stands whole for hours (pollution falls, attacks stop); with it on, 1,000 ore a minute and a raid every few minutes. 15,000 plates last about three hours of game.
- A repair loop and a rocket want the same turrets. What the ship needs last has to be set aside first (`boot72` stops all else for five minutes).
- A study that wants a pack the base does not make by itself (military) stood at the head of the queue for an hour and 237 blue packs lay idle on the belt. What the belts feed goes first.
- `worker-robots-storage-1` is researched, yet each robot still brings only two plates over 120 tiles: the workshop has no iron of its own. A tap from the bus into a chest beside it is the first thing to build next.
- **All 55 robots spent hours on one errand** (seen at 47:15, by listing every robot's order): 125 tiles from the plate chests to the workshop, two plates a trip, 80 seconds. The benches belong beside the plates. Moving nine of them there took ten minutes of game and should have been done thirty hours earlier.
- **Orders outlive their job.** When the workshop gave a job up, its deliveries stayed in the robots' queue and starved the next one: cancel the item-request proxies first.
- `fix()` clears every ghost that is not in the drawing: anything new has to be entered in the drawing (`w.put`) as well, or it vanishes.
- One lost pipe at (-23,-31), with no spare in store, drained every boiler within minutes (47:31, line dropped). Spare pipes come first in the list now.
- Without its four roboports the iron field cannot be mended: its drills, belts and poles lay in store the whole time. Ports before guns.
- **A whole side of the base was bare and no list said so.** `fix()` puts back what the drawing holds, and the drawing had no guns in the west. Six continuations were lost before one look at where enemies stood and where guns stood. Thirty guns there, made before the iron field went on, held where forty at the old places had not.
