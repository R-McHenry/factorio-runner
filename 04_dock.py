"""Step 4: the spidertron asks the network for the iron line's last pieces (toolkit's spider.lua), walks out, its robots build them.
(A chest and a hand beside it were tried first: an inserter has no drop target in a spidertron.)"""
import sys; sys.path.insert(0, 'challenge/lib')
from base import *
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main")
    if g.lua("rcon.print(S.count_entities_filtered{name='requester-chest',position={14.5,7.5}})") == "1":
        g.lua("for _,e in pairs(S.find_entities_filtered{area={{14,6},{15,8}},force=F}) do if e.name~='spidertron' then e.order_deconstruction(F) end end")
    print(fetch(g, {"electric-mining-drill": 1, "transport-belt": 14, "medium-electric-pole": 2}), g.clock())
    spid(g, "go", "-7,67"); ok = g.until("S.count_entities_filtered{name='electric-mining-drill'}>=1 and S.count_entities_filtered{name='entity-ghost',area={{-20,60},{0,78}}}==0", 900, 10, "iron line built")
    print("iron line", ok, g.clock()); spid(g, "go", "14,4")
