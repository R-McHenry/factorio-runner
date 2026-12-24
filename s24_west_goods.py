"""Stage 24: the west works' processing units and low density structures go home by rail: a belt round the works, a station at c -49, and new hands at the Oil works platform."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s23_platform import *
GOODS = dict(c=-49, side="s", end=98, name="West goods")
def goods_belt():
    """low density structures ride the right lane, processing units join from the side on to the left one"""
    p = Plan("west goods belt")
    p.ins(-109, 160, E, "fast-inserter"); p.ins(-109, 158, E, "fast-inserter")
    p.belt([(-108, 160), (-108, 159), (-107, 159), (-107, 152), (-105, 152)]); p.ug(-104, 152, -100, 152); p.belt([(-99, 152), (-97, 152), (-97, 150), (-42, 150), (-42, 100), (-45, 100), (-45, 77)]); p.add("transport-belt", -108, 158, E)
    return p
def goods_stub():
    p = Plan("west goods stub"); r = stub(p, GOODS["c"], "s", GOODS["name"], n=15); assert r["end"] == GOODS["end"], r
    q = Plat(GOODS, False)
    for slots, pole in ((W1, 11), (W2, 18)):
        for i, t in enumerate(slots):
            f = fl("low-density-structure" if i % 2 else "processing-unit")
            p.ins(*q.at(3, t), q.inn, "inserter", **f); p.chest(*q.at(2, t), "iron-chest", bar=12); p.ins(*q.at(1, t), q.inn, "fast-inserter")
        p.add("medium-electric-pole", *q.at(2, pole))
    big(p, [(-42, 74)]); poles(p, [(-44, 82)]); return p
def goods_hands():
    """two of the Oil works' store hands take the new goods"""
    return lua("local n=0 for y,k in pairs{[16.5]='low-density-structure',[23.5]='processing-unit'} do for _,e in pairs(S.find_entities_filtered{type='inserter',position={112.5,y},radius=.4}) do e.set_filter(1,k) n=n+1 end end P(n)")
def goods_calls():
    print(calls("Plates to red-green", [("West goods", {"low-density-structure": 200}, 300), ("Oil works", "empty", 60)], "West goods"))
    return lua("local n=0 for _,t in pairs(game.train_manager.get_trains{}) do if t.get_schedule().group=='Plates to red-green' then for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do i.set_filter(k,k<=20 and 'low-density-structure' or 'processing-unit') n=n+1 end end end end P(n)")
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
