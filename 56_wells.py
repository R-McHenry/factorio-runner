"""Step 56 (145h): crude oil was the stall: the one well down to its floor of 2 a second, no rocket fuel, no plastic. Limit raised: pumpjacks 1 -> 3, on the two other wells (one fresh, 10 a second)."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.lua("for _,p in pairs{{6.5,-10.5},{5.5,-10.5},{2.5,-10.5}} do for _,e in pairs(S.find_entities_filtered{position=p,force=F,type={'pipe','pipe-to-ground'}}) do e.order_deconstruction(F) end end"); time.sleep(4)      # the gas field's link stood on the fresh well: one row further up now
    b = BP(); E(b, "pipe-to-ground", 5, -12, 4); E(b, "pipe-to-ground", 2, -12, 12); E(b, "pumpjack", 5, -11, 8, w=3, h=3); E(b, "pumpjack", 15, -11, w=3, h=3); print(g.paste(b)); time.sleep(12)
    print(g.clock(), g.lua("for _,p in pairs(S.find_entities_filtered{name='pumpjack'}) do rcon.print(p.position.x..','..p.position.y..' '..p.status..' '..serpent.line(p.get_fluid_contents())) end local r=S.find_entities_filtered{name='oil-refinery'}[1] rcon.print(r.status..' '..serpent.line(r.get_fluid_contents())) rcon.print(S.count_entities_filtered{name='entity-ghost'})"))
