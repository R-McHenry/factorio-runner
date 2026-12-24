"""Once only (not needed in a replay): the block was pasted seven combinators short; assembler back to manual for them."""
import sys; sys.path.insert(0, 'challenge/lib')
from base import *
g = Game("main"); h = Hand(g); h.smelt = lambda need: None
g.lua("""local r=S.find_entity('requester-chest',{-12.5,5.5}) local c=r.get_control_behavior() c.set_requests=false
local a=S.find_entity('assembling-machine-1',{-9.5,5.5}).get_control_behavior() a.circuit_set_recipe=false""")
h.craft("constant-combinator", 3); h.craft("arithmetic-combinator", 4)
