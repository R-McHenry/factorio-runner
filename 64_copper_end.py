"""Step 64 (170h): the end of copper at home. 233 copper ore in a storage chest counted as ore at hand, no copper came down the belt any more, and all three furnaces stood waiting for it beside a full iron belt.
Copper is now the electric furnace's work alone, and its chest may ask robots for the ore."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
def turn(g):
    targets(g, 20, copper_plate=0); targets(g, 25, copper_plate=0)
    return g.lua("local s=S.find_entity('constant-combinator',{-11.5,32.5}).get_control_behavior().get_section(1) for i=1,4 do local f=s.get_slot(i) if f.value and f.value.name=='copper-ore' then s.clear_slot(i) rcon.print('copper ore may be asked for') end end")
if __name__ == "__main__": print(turn(Game(sys.argv[1])))
