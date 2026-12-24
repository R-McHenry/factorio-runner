"""Stage 32: construction robots again, and the spider as a fuel cart.
After the raids only 2 construction robots were left at home, so every item request (coal into engines, coal into the
fuel stop's chests, ammunition, modules) stood still and the trains queued at the fuel stop."""
from s31_east_iron import *
from care import *
def hungry(low=20, *groups):
    """engines short of fuel: x, y"""
    return jl(f"R={{}} for _,t in pairs(game.train_manager.get_trains{{}}) do if t.speed==0 then for _,l in pairs(t.carriages) do if l.type=='locomotive' and l.get_fuel_inventory().get_item_count('coal')<{low} and l.get_fuel_inventory().get_item_count('rocket-fuel')<3 then R[#R+1]={{l.position.x,l.position.y}} end end end end") or []
def fuel_cart(low=20, n=60):
    """the spider goes round every standing engine short of coal; its own robots fill them"""
    L = [tuple(v) for v in hungry(low)]
    if not L: return 0
    x, y = pos()[:2]; way = []
    while L:
        b = min(L, key=lambda v: (v[0]-x)**2+(v[1]-y)**2); L.remove(b); way.append(b); x, y = b
    stockup({"coal": min(800, 60*len(way)+50), "repair-pack": 50, "explosive-rocket": 600}, maxmin=1)
    for x, y in way:
        go((x+4, y))
        lua(f"for _,e in pairs(S.find_entities_filtered{{name='locomotive',position={{{x},{y}}},radius=30}}) do local i=e.get_fuel_inventory() if i.get_item_count('coal')<{low} then for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=3}}) do q.destroy() end local slot for j=1,#i do if not slot and not i[j].valid_for_read then slot=j-1 end end if slot then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='coal'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=slot,count={n}}}}}}}}}}}}} end end end P(1)"); run(420)
    return len(way)
def new_robots(n=8):
    """construction robots into every home roboport, by the spider's robots or the home ones"""
    return jl("R={} for _,e in pairs(S.find_entities_filtered{name='roboport'}) do local i=e.get_inventory(defines.inventory.roboport_robot) R[#R+1]={e.position.x,e.position.y,i.get_item_count('construction-robot'),i.get_item_count('logistic-robot')} end")
def port_feed():
    """a requester chest and a hand push new construction robots into the home roboport (40,30) and the one at (134,30)"""
    p = Plan("robot feed")
    p.chest(43, 29, "requester-chest", req={"construction-robot": 10}); p.ins(42, 29, W, "fast-inserter")
    return p
