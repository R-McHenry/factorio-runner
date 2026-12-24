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
def want(x, y, **items):
    """changes how many of an item the requester chest on tile x,y asks for"""
    t = "{"+",".join(f"['{k.replace('_', '-')}']={v}" for k, v in items.items())+"}"
    return lua(f"local T={t} local e=S.find_entities_filtered{{name='requester-chest',position={{{x+.5},{y+.5}}},radius=.6}}[1] local c=e.get_logistic_sections().get_section(1) for i=1,c.filters_count do local s=c.get_slot(i) if s.value and T[s.value.name] then c.set_slot(i,{{value=s.value,min=T[s.value.name]}}) end end P('ok')")
STORE = ['steel-plate','rail','iron-stick','train-stop','electric-mining-drill','steel-furnace','fast-inserter','medium-electric-pole','big-electric-pole','rail-signal','transport-belt','iron-chest','steel-chest','laser-turret','gun-turret','explosive-rocket','explosives','piercing-rounds-magazine','plastic-bar','construction-robot','logistic-robot','coal','iron-plate','copper-plate','repair-pack']
def stock(*names):
    q = "{"+",".join(f"'{i}'" for i in (names or STORE))+"}"
    return jl(f"local n for _,k in pairs(F.logistic_networks.nauvis) do if not n or #k.cells>#n.cells then n=k end end R={{}} for _,i in pairs({q}) do R[i]=n.get_item_count(i) end")
def link31():
    """the poles that tie the new smelter and the two drill rows to the big line"""
    p = Plan("links 31"); p.add("big-electric-pole", 357, 62); p.add("big-electric-pole", 524, -67)
    p.add("medium-electric-pole", 525, -72); p.add("medium-electric-pole", 525, -60); return p
