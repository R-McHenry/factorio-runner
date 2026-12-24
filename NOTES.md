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
From the kit, standing at the start: six solar panels, two accumulators (to come down to one each).

## Log (game time)
- 0:12 plant built; 0:47 red science; 2:28 iron line; 3:02 circuit network; 3:06 copper line; 5:07 control block runs assembler and furnace.

## Rebuild
`fk sim start --kickoff --folder .game/main`, then `python challenge/01_opening.py main`, `02_red.py`, `03_lines.py`, `05_copper.py`, `06_parts.py`, `06_brain.py` (04 is folded into 03). About ten minutes of real time.
A replay from the kit has not been done yet; `06_fix.py` was a one-time repair.

## Learned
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
