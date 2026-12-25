# Run 01: minimal buildings

One of each building, each assembler and furnace tier counting separately. Belts, inserters, pipes, poles, chests, combinators unlimited.
Recipes are switched by circuit from the network's stock. Standard map and kit (`fk sim start --kickoff --folder .game/main`), Space Age on.

## How it works
- `lib/fac.py` drives a game (time only moves inside `run`/`until`) and pastes blueprints as ghosts; `lib/base.py` holds positions and hand moves; `lib/brain.py` builds the control blocks; `lib/st.py GAME` shows a game.
- **Control block** (one per machine, west of its row): a column per recipe, best first. Stage 1: stock < target and parts in stock -> `signal-P = 2^k`.
  A clocked latch holds P for 40 s. Stage 2: the highest bit of P picks the recipe (x 1,000,000) and its parts (x a batch). Two filters send the recipe to the machine and the parts to its request chest.
- The request chest throws out what is no longer asked for; what a machine holds at a switch leaves by the out hand. 40 random switches on a bench: nothing stuck.
- Furnace: the hand's filter follows the choice; a half-fed run (steel 5, brick 2) is fed up before the ore changes.

## Buildings standing (limit one each)
reactor, heat exchanger, steam turbine, offshore pump, roboport, spidertron, assembler 1, stone furnace, lab, burner drill (coal).
**Raised:** electric drills 1 -> 2 at 3h02: the kit's copper ore was gone and copper plates were asked for (real stall); one on iron, one on copper.
Added at one each: assembler 2, steel furnace (9h), pumpjack, refinery, chemical plant (14h), storage tank (28h).
**Raised:** electric drills 2 -> 3 at 24h40: the iron drill's ground was mined out, iron plates at 0 (real stall); two on iron, one on copper.
**Raised:** pumps to 11 between 27h and 29h12. The stall was seen on the bench first, not waited for in the real run: with one plant and one assembler 2, the refinery jams on whichever oil is not used, and a second fluid cannot reach a port that holds the first. Three valves and a one-way door at the plant, four and a door at assembler 2, two at the plant's outlets.
From the kit, standing at the start: six solar panels, two accumulators (to come down to one each).

## Log (game time)
- 14:00 oil works; 17:56 first blue packs; 24:40 iron drill moved, a second one; 29:12 advanced oil with fluid switching.
- 0:12 plant built; 0:47 red science; 2:28 iron line; 3:02 circuit network; 3:06 copper line; 5:07 control block runs assembler and furnace.

## Second job: a second game from the kit (the first game's save, 101h, was lost with its machine)
The log above is the first game's. The second replays its steps with what they taught, in another order; its own log:
- 0:18 electric drill; 1:57 circuit network; 3:12 control block on assembler 1 and the furnace; 5:30 assembler 2; 11:20 oil; 15:00 blue packs.
- **Raised:** electric drills 1 -> 2 at 1:57 (copper ore gone); 2 -> 3 at 20:19 (the iron drill's ground mined out, ore falling from 1000 to 360).
- 25:12 advanced oil with valves; 25:51 speed modules; 29:35 electric furnace; 36:00 purple packs; 49:53 beacon; 58:33 ore trunk (step 34); 69:10 automation-3; 71:47 assembler 3 (its wires only at 83:40, see Learned).
- **Raised:** electric drills 3 -> 4 at 25:59 (stone line, none was mined); 4 -> 9 at 44:45 (iron ore at 0, six on iron); 9 -> 10 at 64:34 (copper ore ended, all furnaces locked; four on copper). Worn-out drills are moved, not added to (step 40).
- **Raised:** boilers 1 -> 2 and steam turbines 1 -> 2 at 82:30: the last fuel cell burnt, 2.9 MW asked, 2.05 MW left.
- 51:00-52:30 stood still, no coal (the moved burner drill had no first fuel). 63:00-64:30 stood still, copper ore ended. 66:30 blackout: fifty spent cells filled the reactor (step 36 should run right after step 16).
- 68:44 pipe fields as oil buffers; 80:00 basic oil; 81:44 the one pumpjack on a fresh well.
- Still one of each: assemblers 1, 2, 3, stone, steel and electric furnace, plant, refinery, pumpjack, tank, lab, beacon, roboport, reactor, heat exchanger.
- **Next:** rocket silo (study at 27 % at 82:33), platform, space packs, logistic-system, then planets. Science reached: red, green, blue, purple.

### Only drawn or run on a bench so far (free items)
- `lib/space.py`, `bench/s1.py`: science platform with one collector, one crusher (recipe by circuit from the hub's stock), one assembler 1, four solar panels: 600 space packs an hour.
- `bench/s2.py`, `bench/s3.py`: silo, starter pack, platform filled by rockets, packs down to the landing pad: 4 rockets in all.

### How the limit is counted
One of each over the whole world until space science runs: assembler 1 is taken up from Nauvis and flown to the platform, and so are four of the kit's six solar panels.

## Rebuild
`fk sim start --kickoff --folder .game/main`, then `python challenge/NN_*.py main` in this order: 01 02 03 05 06_parts 06_brain 07 08 10 `09 go` 11 ...
(04 and 06_fix belong to the first game.) Second game's order: 01 02 03 05 06_parts 06_brain 07 08 10 `09 go` 31 32 15 16 36 33 34 35 `19 go` 37 38 39 40 41 42 43 26 27. To step 9 it takes about fifteen minutes.

## Learned
- **A machine pushes what is in its fluid box back into the pipe when its recipe changes**, and a recipe whose only fluid is water joins both input ports of a plant, so water ran out of the second. An open pump right at the port stops both: the leftover is voided.
- Pumps built before their wires run open for a moment. A shared pipe has to be taken up and relaid once everything is wired.
- A recipe chosen while its fluid cannot come holds its machine for ever (lubricant waiting for a refinery jammed on gas). Fluid recipes get only some of six turns of a slow clock (`phase`).
- One port, several fluids, no flush pump: a valve pump lets in one 20-unit pulse at a time while the machine holds little of it, shuts six seconds before a switch, and the machine drinks the pipe empty (under 2 s at any length). A machine's own box takes four runs' worth and is voided by the recipe change.
- A plant's left port is water in every two-fluid recipe; a recipe with one fluid takes it at either port.
- A refinery with `read_contents` shows its fluids on the wire: its box only fills when the pipe behind it is full, a level gauge without a tank.
- A stone furnace that is the only maker of iron can lock itself: half a steel run inside, no plates left. Steel now asks for fifty plates in stock.
- A shorter recipe list leaves stale columns that still vote (196 red packs): `tidy` orders them out.
- A paste writes the target combinators anew: order things after the paste.
- An assembler ignores the count of recipe signals and picks by the game's item order; reading its ingredients back mixes into its own choice. So the choice is made before it.
- Inserters cannot load a spidertron and `carry` is refused; its own logistic requests (toolkit `spider.lua requests`) work.
- A circuit or copper wire over nine tiles is dropped without a word; `BP.check` prints it.
- A paste over a standing inserter does not upgrade it; order the upgrade.
- **Stock that cannot move is worse than none.** With ore on a belt and barred from the request chests, 888 copper ore in storage kept "copper" chosen in all three furnaces after the drill ran dry: nothing was smelted for 90 minutes. And the chest at the belt's end is what tells the network there is ore: without it no furnace chooses that metal.
- The logistic area ends at y 33: an out-chest half a tile outside kept 660 plates.
- A machine pasted apart from its block has no wires to it. Paste the whole row again.
- Smelting is the ceiling (about 6,300 plates an hour with one of each furnace): high plate targets fill the lulls.
- A plant with one oil port loses the turn after a burn-off turn: the rest in the pipe bars the gas. No by-products, no such turns: basic oil whenever solid fuel is plenty.
- Pipes are a free tank: a field of fifty on the gas line.
