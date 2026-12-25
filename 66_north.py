"""Step 66 (175h): copper from the north after all: 431,000 ore 215 tiles away. A spidertron calls ground into being two chunks about it (measured: the ground of the wreck save), and the nests lie from x 83, y -247 on.
So it never goes further than (-1,-187): row -8 comes into being only from x -96 to 63, where no nest is. One drill, one belt; the ore ends in a chest at the edge of the robots' field (step 64 lets the electric furnace ask for ore). No limit raised: a dry copper drill moves."""
import sys; sys.path[:0] = ["challenge/lib", "challenge"]
from brain import *
def line():
    b = BP(); belt(b, [(18, -206), (18, -176), (-5, -176), (-5, -30), (-8, -30), (-8, -16)])
    p = [(17, -205), (17, -197), (17, -189), (17, -181), (19, -175), (11, -175), (3, -175), (-4, -175)]+[(-4, y) for y in range(-166, -30, 9)]+[(-9, -26), (-9, -17)]
    poles(b, p, links=list(zip(p, p[1:]))); E(b, "electric-mining-drill", 17, -209, 8, w=3, h=3)
    E(b, "inserter", -8, -15, 0); E(b, "storage-chest", -8, -14); return b      # its filter is set to copper ore by hand: 2,400 solid fuel filled it at 214h
def grounds(g): return g.lua("local n,y0=0,0 for c in S.get_chunks() do if S.is_chunk_generated(c) then n=n+1 y0=math.min(y0,c.y) end end rcon.print('chunks '..n..' north to '..y0..' nests '..S.count_entities_filtered{force='enemy'})")
def near(g, limit=200): return g.until("(function() local e=S.find_entities_filtered{name='spidertron'}[1] return (not e.autopilot_destination) and S.count_entities_filtered{type='entity-ghost',position=e.position,radius=19}==0 end)()", limit, 3, "ghosts near the spider")
if __name__ == "__main__":
    g = Game(sys.argv[1]); g.studies = False; learn(g); b = line(); n = {}
    for e in b.ents: n[e["name"]] = n.get(e["name"], 0)+1
    print(n, grounds(g)); targets(g, 5, transport_belt=n["transport-belt"]+15); print(bring(g, {k: n[k] for k in ("transport-belt",)}, 14400), flush=True)
    print(fetch(g, {**n, "transport-belt": n["transport-belt"]+3}, 200)); targets(g, 5, transport_belt=20)
    print(g.paste(b), flush=True)
    for y in [-14]+list(range(-40, -160, -24))+[-160]: spid(g, "go", f"-3,{y}"); print(y, near(g), g.clock(), flush=True)
    spid(g, "go", "-3,-174", "-3,-187"); print(near(g), grounds(g), flush=True); spid(g, "go", "-1,-187"); print(g.until("S.count_entities_filtered{name='entity-ghost',area={{-20,-215},{40,-100}}}==0", 240, 3, "north built"), grounds(g), flush=True)      # never east of x 0: from 4,-158 the ground of a nest came up (first try, replayed)
    link = g.lua("local a=S.find_entity('medium-electric-pole',{-8.5,-16.5}) local best for _,p in pairs(S.find_entities_filtered{type='electric-pole',position={-8.5,-16.5},radius=9}) do if p.electric_network_id~=a.electric_network_id then a.get_wire_connector(5,true).connect_to(p.get_wire_connector(5,true)) rcon.print('joined '..p.position.x..','..p.position.y) break end end")
    print(link); g.run(20); print(g.lua("for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do rcon.print('ghost '..e.ghost_name..e.position.x..','..e.position.y) end local e=S.find_entity('electric-mining-drill',{18.5,-207.5}) rcon.print(e and e.status or 'no drill')"))
    spid(g, "requests", "clear", "construction-robot=10:10"); spid(g, "go", "-3,-160", "-3,-40", "14,4"); print(g.clock(), grounds(g))
