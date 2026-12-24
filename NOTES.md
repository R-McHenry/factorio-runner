# Run 07, train-design

**The point of this run:** one kind of cargo train that can carry anything. Every pickup stop is called `Load`; every train has the
same timetable (`Load` until full, then `Depot`) with two interrupts: **Deliver** (whatever I carry, go to `Drop [that item]`, by the
wildcard signal) and **Refuel** (below 25 coal, go to `Fuel`). Stations tell each other over radars what they want: a Drop puts "trains
I can still take" on the radar wire, a Load opens only when a full load waits AND somebody wants one. No train is assigned to a line.

## What stands in the real run (`.game/main`, from the kit, ghosts and robots only)
| stage | script | game time | what |
|---|---|---|---|
| 0 | `s0_opening.py` | 0:18 | reactor, three roboports, burner pits, eight robot-served benches |
| 1 | `s1_plates.py` | 1:11 | electric mines, 24 iron and 12 copper furnaces |
| 2 | `s2_steel.py` | 1:30 | steel, stone, nine labs, benches of four for red and green |
| 3 | `s3_research.py` | 1:54 | railway known |
| 4 | `s4_trains.py` | 2:15 | signals, circuits, big poles known |
| 5 | `s5_line.py` | 3:53 | the first line whole (1,475 pieces): depot, fuel stop, tee, iron mine, smelter of 48 |
| 6 | `s6_first_trains.py` | 4:00 | first train running by itself; eastern iron smelted |

## Works on a free bench (scratch copy of the same map, `.game/scout`, items free)
- `lab/bench.sh`: two items, two Loads, two Drops, three trains; both Drops filled to exactly two trainloads, then all trains went home.
- `lab/bench_town.py`: the whole first line: 48 furnaces, 783 plates a minute with two trains, refuelling by itself.

## How to play it again
`python -m fk sim start --kickoff --folder .game/main`, then in `challenge/`: `python make_plant.py`, then `s0` to `s6` in order (each
loads the save of the one before; all of it takes about six minutes of real time). `.game/scout` is the same map for benches.

## Fair play
Ghosts, robots, the kit's spidertron and orders a player can give from the map. The benches' recipes are set by the script while it
plays (`Workshop` in `run.py`), as a player at the screen would. When a recipe changes, what the machine gives back goes into that bench's chest.
Nothing is created. Nothing is drawn on ground that has not been seen: the spider walks a route first.

## Learned
- Hands put items on the far lane only: a Drop's two wagons need a belt each, joined head on from both sides, or it gives half a belt.
- Loading chests need a bar (12 slots), or the first chests on the belt hoard and the last wagon waits.
- A train that joins a group takes the group's old timetable: after changing the timetable, no old train may be left.
- A splitter drawn over a running belt is refused without a word: lift the belt first (`Run.splice`).
- A medium pole reaches 3 tiles: a station's radar and outer combinators need one of their own.
- Benches must never wait for an inserter that a recipe competes for: they all stood still, each lacking the hand the others should make.
