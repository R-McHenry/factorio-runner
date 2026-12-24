"""Stage 36: four roboports from the oil works to the steam plant, 48 tiles apart: the home network reaches the plant and the coal field,
so its robots mend and rearm there without the spidertron. The plant's belt and pipe had been cut four times."""
from s35_near_copper import *
ROAD = [(296, -34), (328, -80), (332, -127), (378, -175)]
def road():
    p = Plan("robot road")
    for x, y in ROAD: p.add("roboport", x, y); p.add("big-electric-pole", x+4, y+1)
    return p
def cut(x0, y0, x1, y1):
    """takes the copper wire between two poles away"""
    return lua(f"local W=defines.wire_connector_id.pole_copper local a=S.find_entities_filtered{{type='electric-pole',position={{{x0},{y0}}},radius=.6}}[1] local b=S.find_entities_filtered{{type='electric-pole',position={{{x1},{y1}}},radius=.6}}[1] if not a or not b then P('no pole') return end P(a.get_wire_connector(W,true).disconnect_from(b.get_wire_connector(W,true)))")
MINE_GRID = [(374.5, -149.5), (381.5, -149.5), (388.5, -149.5), (395.5, -149.5), (403.5, -149.5), (378.5, -141.5), (380.5, -141.5), (387.5, -141.5), (394.5, -141.5), (401.5, -141.5), (409.5, -137.5), (411.5, -144.5),
             (411.5, -150.5), (378.5, -136.5), (385.5, -136.5), (388.5, -135.5), (399.5, -135.5), (403.5, -157.5), (403.5, -160.5), (401.5, -160.5), (401.5, -164.5), (412.5, -160.5)]
def own_grid():
    """the plant's coal mine and the two engines (408.5,-164.5) and (408.5,-161.5) get a grid of their own: a blackout can not stop its drills any more.
    (Four new engines were to stand further south, but there are cliffs.)"""
    lua("for _,q in pairs{{403.5,-166.5},{403.5,-163.5},{416.5,-163.5}} do for _,e in pairs(S.find_entities_filtered{type='electric-pole',position=q,radius=.4}) do e.order_deconstruction(F) end end P(1)")
    p = Plan("own grid"); p.add("medium-electric-pole", 403, -161); p.add("medium-electric-pole", 401, -165); p.add("medium-electric-pole", 412, -161); p.place(poles=False)
def isolate():
    """every copper wire between the poles of MINE_GRID and any other pole goes away; the chain inside is wired"""
    m = "{" + ",".join(f"['{x},{y}']=true" for x, y in MINE_GRID) + "}"
    n = lua(f"local M={m} local W=defines.wire_connector_id.pole_copper local n=0 for _,e in pairs(S.find_entities_filtered{{type='electric-pole',area={{{{365,-172}},{{420,-130}}}}}}) do local k=e.position.x..','..e.position.y if M[k] then local c=e.get_wire_connector(W,true) for _,l in pairs(c.connections) do local o=l.target.owner if not M[o.position.x..','..o.position.y] then c.disconnect_from(l.target) n=n+1 end end end end P(n)")
    L = [wire(*a, *b) for a, b in (((403.5, -149.5), (403.5, -157.5)), ((403.5, -157.5), (403.5, -160.5)), ((403.5, -160.5), (401.5, -160.5)), ((403.5, -160.5), (401.5, -164.5)), ((403.5, -160.5), (412.5, -160.5)))]
    return n, L, jl(f"local M={m} R={{}} for _,e in pairs(S.find_entities_filtered{{type='electric-pole',area={{{{365,-172}},{{420,-130}}}}}}) do local k=(M[e.position.x..','..e.position.y] and 'mine ' or 'main ')..e.electric_network_id R[k]=(R[k] or 0)+1 end")
def turn_row():
    """the coal train's southern belt (y -154) turns round and feeds the plant's belt: ten more drills for the boilers"""
    n = lua("local n=0 for _,e in pairs(S.find_entities_filtered{type='transport-belt',area={{383,-154},{397,-153}}}) do e.direction=4 n=n+1 end P(n)")
    p = Plan("turned row"); p.belt([(397, -154), (401, -154)]); p.place(poles=False); return n
