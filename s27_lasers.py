"""Stage 27: laser turrets where the raids come in: they need no rounds, and there is power to spare."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s26_depots import *
COAL_L = [(373, -160), (373, -157), (386, -140), (400, -140), (398, -169), (386, -169), (372, -149)]
IRON_L = [(299, -64), (299, -50), (299, -30), (291, -66)]
BLUE_L = [(212, -46), (222, -46)]
PLANT_L = [(418, -201), (418, -189), (418, -182), (385, -201), (385, -189), (385, -183), (395, -206), (409, -206), (398, -176), (331, -166), (331, -153)]
def lasers(pts, name):
    """each with a pole that reaches it, if none stands near"""
    p = Plan(name)
    for x, y in pts: p.add("laser-turret", x, y)
    return p
def coal_tap():
    """two of the iron smelter's coal chests turn into provider chests: coal for engines and for the fuel stop's front chest"""
    return lua("for _,q in pairs{{102.5,91.5},{107.5,91.5}} do local e=S.find_entities_filtered{type='container',position=q,radius=.4}[1] P(e and e.name, e and e.order_upgrade{target='passive-provider-chest',force=F}) end")
HOME_KINDS = PACKS+("automation-science-pack", "logistic-science-pack", "chemical-science-pack")
def chores():
    """asked for again as time goes by: packs for the labs, coal for engines in the robots' reach and for the fuel stop"""
    packs(); packs(24, (45, 15, 62, 36), HOME_KINDS); fuel_up("rocket-fuel", 10, 5); [feed(70, y, {"rocket-fuel": 100}) for y in (91, 75, 87)]      # until minute 2420: coal, which robots took from the iron smelter
def stone_taps():
    """two hands on the brickworks' belt give stone to the robots, for rails"""
    p = Plan("stone taps"); f = {**fl("stone"), **K("stone", 1500)}
    p.ins(68, -3, W, "fast-inserter", **f); p.chest(67, -3, "passive-provider-chest"); p.ins(70, -3, E, "fast-inserter", **f); p.chest(71, -3, "passive-provider-chest"); poles(p, [(68, -5), (74, -4)]); return p
def regroup(old, new, items):
    """one empty train of group `old` leaves it for the group `new`, its wagon slots set to `items`; then give the new group its round with calls()"""
    F2 = "{" + ",".join(f"'{i}'" for i in items) + "}"
    return lua(f"local L={F2} for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group=='{old}' and t.get_item_count()==0 then for i=s.interrupt_count,1,-1 do s.remove_interrupt(i) end s.group='{new}' for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do i.set_filter(k,L[(k-1)%#L+1]) end end P('moved',t.id,t.get_schedule().group) return end end P('none empty')")
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
