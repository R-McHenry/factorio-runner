"""Stage 30: more ore. Two further drill columns on the iron field, joining the mine's two belts; ghosts of plain belts turn to fast ones when the stock has no plain ones."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s29_keel_flight import *
FB = "fast-transport-belt"
def belts_fast(x0, y0, x1, y1):
    """broken plain belts are put back as fast ones"""
    return lua(f"local k=0 for _,e in pairs(S.find_entities_filtered{{name='entity-ghost',ghost_name='transport-belt',area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do local p,d=e.position,e.direction e.destroy() if S.create_entity{{name='entity-ghost',inner_name='{FB}',position=p,direction=d,force=F}} then k=k+1 end end P(k)")
def iron_more():
    p = Plan("more iron")
    p.belt([(279, -62), (279, -44), (285, -44)], kind=FB); p.belt([(303, -62), (303, -44), (296, -44)], kind=FB)
    for y in (-62, -59, -55, -52, -48): p.add(DR, 280, y, W)
    for y in (-54, -51, -48): p.add(DR, 276, y, E)
    for y in (-62, -59, -55, -52): p.add(DR, 300, y, E)
    for y in (-55, -52): p.add(DR, 304, y, W)
    poles(p, [(280, -63), (280, -56), (280, -49), (302, -63), (302, -56), (304, -49)]); return p
FE_PLATES = [(95, 125, 133, 126), (132, 76, 133, 126)]
FE_ORE = [(100, 76, 101, 124), (109, 76, 110, 98), (109, 98, 111, 124)]
MODBOX = (270, -90, 312, -40)
def stranded():
    """trains that are on their way, stand still, and have an engine without fuel: [(x, y)] of the empty engines"""
    return jl("R={} for _,t in pairs(game.train_manager.get_trains{}) do if t.speed==0 and t.state==0 then for _,l in pairs(t.carriages) do if l.type=='locomotive' and l.get_fuel_inventory().is_empty() then R[#R+1]={l.position.x,l.position.y} end end end end") or []
def rescue():
    """the spider brings coal to stranded engines"""
    L = stranded()
    if not L: return 0
    print("  stranded engines", L); stockup({"coal": 200, "repair-pack": 50, "explosive-rocket": 600}, maxmin=1)
    for x, y in L:
        go((x+4, y)); lua(f"for _,e in pairs(S.find_entities_filtered{{name='locomotive',position={{{x},{y}}},radius=30}}) do local i=e.get_fuel_inventory() local c=i.get_item_count() if c<20 then for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=3}}) do q.destroy() end local slot for j=1,#i do if not slot and (not i[j].valid_for_read or i[j].name=='coal') then slot=j-1 end end S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='coal'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=slot,count=40}}}}}}}}}}}} end end P(1)"); run(600)
    return len(L)
def round30(): chores(); rescue()
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
