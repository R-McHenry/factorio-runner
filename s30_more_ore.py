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
def iron_turns():
    """three trains share the iron station: none waits there long, and the red-green one goes only for what its chests take"""
    calls("Iron to red-green", [("Iron", {"iron-plate": 2500}, 25), ("Red-green works", "empty", 60)], "Red-green works")
    calls("Iron to steel", [("Iron", {"iron-plate": 7000}, 60), ("Steel works", "empty", 120)])
    return calls("Plates to blue", [("Iron", {"iron-plate": 2000}, 40), ("Copper", {"copper-plate": 1500}, 30), ("Blue works metals", "empty", 90)], "Iron")
def blue_slots():
    return lua("for _,t in pairs(game.train_manager.get_trains{}) do if t.get_schedule().group=='Plates to blue' then for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do i.set_filter(k,k<=26 and 'iron-plate' or 'copper-plate') end end end end P('ok')")
def blue_iron():
    """the second blue works train carries iron in one wagon and copper in the other"""
    r = calls("Copper to blue", [("Iron", {"iron-plate": 3900}, 45), ("Copper", {"copper-plate": 1000}, 20), ("Blue works metals", "empty", 90)])
    return r, lua("for _,t in pairs(game.train_manager.get_trains{}) do if t.get_schedule().group=='Copper to blue' then for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do i.set_filter(k,k<=32 and 'iron-plate' or 'copper-plate') end end end end P('ok')")
def up(items, wait=8):
    """one rocket: the spider fetches the load and parts for the next rocket, waits until one stands ready, loads it, sends it"""
    stockup({**items, "low-density-structure": 100, "processing-unit": 100, "explosive-rocket": 600}, maxmin=1.5); round30(); T = trunk()
    lack = {k: v-T.get(k, 0) for k, v in items.items() if T.get(k, 0) < v}
    if lack: print("  short of", lack)
    go((-104, 170))
    for i in range(wait):
        if silo()["st"] == 7: break
        silo_lds(2); run(600)
    if silo()["st"] != 7: print("  no rocket", silo()); return False
    return rocket_with(items)
def patrol(n=2, reach=200, box=(-700, -500, 800, 500)):
    """clears the n nests nearest to our own things, each from the side that faces us, at full health and with full racks"""
    done = 0
    for x, y, k, d, (ox, oy) in clusters(reach):
        if done >= n: break
        if not (box[0] < x < box[2] and box[1] < y < box[3]): continue
        a = arms_left()
        if a[0] < 2600 or a[1] < 420: stockup({"explosive-rocket": 600, "repair-pack": 50, "laser-turret": 5, "medium-electric-pole": 5}, maxmin=1); chores()
        if arms_left()[0] < 2300 or arms_left()[1] < 250: print("  not fit", arms_left()); break
        q = max(1, math.hypot(ox-x, oy-y)); siege(x, y, round(x+45*(ox-x)/q), round(y+45*(oy-y)/q), maxmin=2); done += 1
    stockup({"explosive-rocket": 600, "repair-pack": 50, "laser-turret": 5, "medium-electric-pole": 5}, maxmin=1); return done
def round30(): chores(); rescue()
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
