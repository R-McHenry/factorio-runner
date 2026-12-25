"""One round of keeping the base alive: chores, plant, research, rounds for guns, repairs wherever ghosts lie out of the robots' reach, nests."""
from s35_near_copper import *
def far_ghosts():
    """ghosts out of the home robots' reach, in groups: [(x, y, n)]"""
    g = jl("R={} local n for _,k in pairs(F.logistic_networks.nauvis) do if not n or #k.cells>#n.cells then n=k end end for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do if not n.find_cell_closest_to(e.position).is_in_construction_range(e.position) then local k=math.floor(e.position.x/24)..','..math.floor(e.position.y/24) R[k]=R[k] or {e.position.x,e.position.y,0} R[k][3]=R[k][3]+1 end end")
    return sorted([tuple(v) for v in (g.values() if isinstance(g, dict) else g)], key=lambda v: -v[2])
def mend_far(most=8):
    """parts for all those ghosts, then a walk past the groups"""
    G = far_ghosts()
    if not G: return
    G = G[:most]; W = {}
    for x, y, n in G:
        x0, y0 = math.floor(x/24)*24, math.floor(y/24)*24
        for k, v in wants((x0, y0, x0+24, y0+24)).items(): W[k] = W.get(k, 0)+v
    print("  mending", [(round(x), round(y), n) for x, y, n in G], W)
    stockup({**{k: v+2 for k, v in W.items()}, "explosive-rocket": 600, "repair-pack": 50, "construction-robot": 20}, maxmin=.8)
    x, y = pos()[:2]
    while G:
        b = min(G, key=lambda v: math.hypot(v[0]-x, v[1]-y)); G.remove(b); x, y = b[:2]
        build((math.floor(x/24)*24+12, math.floor(y/24)*24+12), stay=10)
def cycle(minutes=1.2, nests_=True, reach=150, need=400):
    round34(); G = far_ghosts()
    if sum(v[2] for v in G) > 3: mend_far()
    low = int(lua("local n=0 for _,e in pairs(S.find_entities_filtered{name='gun-turret',force=F}) do if e.get_inventory(1).get_item_count()<4 then n=n+1 end end P(n)"))
    if low > 9 and stock("piercing-rounds-magazine")["piercing-rounds-magazine"] > 150: rounds(6, 15)
    if nests_ and arms_left()[1]+max(0, stock("explosive-rocket")["explosive-rocket"]) > need: patrol(1, reach)
    if arms_left()[1] >= 250: go((394, -174))      # its post between jobs: the steam plant is what raids cut most
    guard(minutes, idle=round34)
    print(f"{tick()/3600:.0f} min, {watts()} MW, guns low {low}", rates(), arms_left()[:2], stock("explosive-rocket", "piercing-rounds-magazine", "utility-science-pack", "production-science-pack", "space-science-pack", "laser-turret", "electric-mining-drill"))
def kick(n=25, item='coal'):
    """a dead plant: the spider's robots put n coal into every boiler, so that drills and hands move again"""
    lua(f"for _,e in pairs(S.find_entities_filtered{{name='boiler',area={{{{370,-230}},{{425,-140}}}}}}) do local i=e.get_fuel_inventory() if i.is_empty() then for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=1}}) do q.destroy() end S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='{item}'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=0,count={n}}}}}}}}}}}}} end end P(1)")
def coal_from_chests(n=2):
    """coal without robots: the spider takes down n full wooden chests of the fuel stop and draws them again"""
    go((66, 74)); q = jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{name='wooden-chest',area={{{{50,60}},{{90,100}}}}}}) do local k=e.get_inventory(1).get_item_count('coal') if k>300 and #R<{n} then R[#R+1]={{math.floor(e.position.x),math.floor(e.position.y)}} e.order_deconstruction(F) end end")
    ask(**{**{k: v for k, v in trunk().items()}, "coal": 1600, "wooden-chest": 4, "explosive-rocket": 600, "repair-pack": 50, "construction-robot": 20}); run(700)
    p = Plan("chests again"); [p.chest(x, y, "wooden-chest") for x, y in q]; p.place(); run(200); return trunk().get("coal", 0)
def revive():
    """a dead plant: parts, coal, repair, kick"""
    W = wants(PLANT); print("  dead plant", W)
    stockup({**{k: v+1 for k, v in W.items() if k != "piercing-rounds-magazine"}, "explosive-rocket": 600, "repair-pack": 50, "construction-robot": 20}, maxmin=.5)
    print("  coal", coal_from_chests()); build((398, -150), (398, -162), stay=8); kick(18); go((398, -172)); run(420); go((398, -196)); run(480); print("  plant", watts(), wants(PLANT), f"{tick()/3600:.1f}")
def nest_near(px,py):
    c=min(clusters(400),key=lambda c:math.hypot(c[0]-px,c[1]-py)); X,Y,k,d,(ox,oy)=c; q=max(1,math.hypot(ox-X,oy-Y)); return siege(X,Y,round(X+45*(ox-X)/q),round(Y+45*(oy-Y)/q))
