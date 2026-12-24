"""Stage 2, the first line: the far iron (c 291), coal (c 73), the iron smelter (c 105 in, c 137 out)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tf")); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from line import *
from s1_home import *
X0, X1 = 54, 308
FE_MINE = dict(c=291, side="n", end=-10, name="Fe mine"); FE_IN = dict(c=105, side="s", end=98, name="Fe smelter")
FE_OUT = dict(c=137, side="s", end=98, name="Iron"); COAL = dict(c=73, side="s", end=98, name="Coal mine")
def track1():
    p = Plan("line 1")
    main(p, X0, X1); east_end(p, X1)
    e = p.track(X0, YW, 12, "L2S11R10"); p.signal(e[0]); p.signal(e[14])
    assert e[-1][1:] == (YE, 4), e[-1]
    p.track(e[-1][0], YE, 4, f"S{(X0-e[-1][0])//2}")
    for x in (170, 202, 234, 266): p.signal((x, YE, 4)); p.signal((x, YW, 12))
    return p
def stubs1(which=(FE_MINE, FE_IN, FE_OUT, COAL)):
    p = Plan("stubs 1")
    for s in which:
        r = stub(p, s["c"], s["side"], s["name"], n=15 if s["end"] == 98 else 24); assert r["end"] == s["end"], (r, s)
    return p
def mine_fe():
    """24 drills on two belts that run down both sides of the platform"""
    p = Plan("far iron")
    c = FE_MINE["c"]
    for b in (c-5, c+4):
        for y in (-66, -62, -59, -55, -52, -48): p.add(DR, b-3, y, E); p.add(DR, b+1, y, W)
        p.belt([(b, -66), (b, FE_MINE["end"]+20)])
        for y in (-63, -56, -49, -42, -35, -28, -21, -14, -7): p.add("medium-electric-pole", b+1, y)
    load(p, FE_MINE, True); load(p, FE_MINE, False)
    return p
def big(p, pts):
    for x, y in pts: p.add("big-electric-pole", x, y)
def power_line():
    """big poles between the tracks to the mine, and south into the smelter ground"""
    p = Plan("power line")
    poles(p, [(131, 41), (131, 48)])
    big(p, [(120, 52), (134, 52), (164, 52), (194, 52), (224, 52), (254, 52), (284, 52), (299, 25), (299, -4), (120, 82)])
    poles(p, [(127, 52), (113, 84), (129, 84)])
    return p
def fe_in(sides=("w",)):
    p = Plan("iron smelter")
    for k in sides:
        unload(p, FE_IN, k == "w", "iron-ore", coal=True)
        p.add("medium-electric-pole", FE_IN["c"]+(-4 if k == "w" else 3), FE_IN["end"])
    yb = smelter(p, FE_IN, sides); c = FE_IN["c"]; y0 = FE_IN["end"]
    if "w" in sides: p.belt([(c-10, y0+2), (c-10, yb), (FE_OUT["c"]-5, yb), (FE_OUT["c"]-5, 76)]); p.belt([(c, y0+2), (c, yb-1)])
    if "e" in sides:
        p.belt([(c+10, y0+2), (c+10, yb-2)]); p.ug(c+10, yb-1, c+10, yb+1); p.belt([(c+10, yb+2), (c+11, yb+2), (c+11, yb+1)])
    return p
def fe_out(hand="inserter"):
    p = Plan("iron load"); load(p, FE_OUT, True, hand=hand); return p
def coal_far():
    """four drills north of the line, a belt under both tracks to the coal stub"""
    p = Plan("coal load"); c = COAL["c"]
    for x in (52, 55):
        p.add(DR, x, 43, S)
        p.add(DR, x, 47, N)
    p.belt([(52, 46), (58, 46), (58, 48)]); p.ug(58, 49, 58, 52); p.ug(58, 53, 58, 56); p.belt([(58, 57), (58, 75), (c-5, 75), (c-5, 89)])
    load(p, COAL, True); poles(p, [(58, 44), (59, 49), (59, 53), (59, 60), (59, 68), (64, 74)])
    return p
INACT = lambda sec: {"type": "inactivity", "compare_type": "or", "ticks": sec*60}
def cond_load(sec=30): return [{"type": "full", "compare_type": "or"}, INACT(sec)] if sec else [{"type": "full", "compare_type": "or"}]
UN = [{"type": "empty", "compare_type": "or"}, INACT(15)]
def auto():
    """every train set to run by its timetable (the switch in its window)"""
    return lua("local n=0 for _,t in pairs(game.train_manager.get_trains{}) do if t.manual_mode and #t.carriages==4 then t.manual_mode=false n=n+1 end end P('set to run',n)")
def fuel_rule(station="Coal mine", n=6):
    """each train goes to the coal station, where hands fill both locomotives, when one has fewer than n coal"""
    return lua(f"""local k=0 for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() for i=s.interrupt_count,1,-1 do s.remove_interrupt(i) end
      s.add_interrupt{{name='fuel',inside_interrupt=false,conditions={{{{type='fuel_item_count_any',compare_type='or',condition={{first_signal={{type='item',name='coal'}},constant={n},comparator='<'}}}}}},targets={{{{station='{station}',wait_conditions={{{{type='time',compare_type='or',ticks=1800}}}}}}}}}} k=k+1 end P('fuel rule on',k)""")
def fuel_hands(p, st, west=True):
    """beside a coal platform: from the outermost chests on to both locomotives"""
    q = Plat(st, west)
    p.ins(*q.at(2, 7), q.fwd); p.chest(*q.at(2, 6), "wooden-chest", bar=4); p.ins(*q.at(1, 6), q.inn); p.add("medium-electric-pole", *q.at(3, 6))
    p.ins(*q.at(2, 21), q.back); p.chest(*q.at(2, 22), "wooden-chest", bar=4); p.ins(*q.at(1, 22), q.inn); p.add("medium-electric-pole", *q.at(3, 22))
def coal_more():
    p = Plan("coal more")
    p.add(DR, 48, 45, N)
    p.belt([(39, 46), (46, 46)]); p.ug(47, 46, 51, 46)
    for x, y, d in ((39, 47, N), (42, 47, N), (45, 47, N)): p.add(DR, x, y, d)
    poles(p, [(48, 48)]); fuel_hands(p, COAL); return p
def tlook():
    return lua("local N={} for k,v in pairs(defines.train_state) do N[v]=k end for _,t in pairs(game.train_manager.get_trains{}) do local s=t.schedule local f={} for _,l in pairs(t.locomotives.front_movers) do f[#f+1]=l.get_fuel_inventory().get_item_count() end for _,l in pairs(t.locomotives.back_movers) do f[#f+1]=l.get_fuel_inventory().get_item_count() end P(t.id,N[t.state],'to',s and s.records[s.current].station,'cargo',serpent.line(t.get_contents()):gsub('quality = \"normal\"',''),'fuel',table.concat(f,'/'),'at',math.floor(t.front_stock.position.x),math.floor(t.front_stock.position.y)) end")
def trains1():
    p = Plan("trains 1")
    train(p, FE_IN, "iron-ore", "Fe mine", "Fe smelter", cond=cond_load(0), group="Iron ore")
    train(p, COAL, "coal", "Coal mine", "Fe smelter", cond=[{"type": "time", "compare_type": "or", "ticks": 7200}], group="Coal")
    for q in p.sched: q["schedule"]["records"][1]["wait_conditions"] = UN
    return p
def mixed(p, st, a, b, src_a, src_b, dst, na=4000, nb=4000, group=None, fuel=("coal", 20), wait=20):
    """a train with one wagon for a and one for b (their slots are filtered), which calls at both sources and then at dst"""
    n0 = len(p.ents)
    train(p, st, a, src_a, dst, group=group or f"{a}+{b}", fuel=fuel)
    w = [e for e in p.ents[n0:] if e["name"] == "cargo-wagon"]
    for e, it in zip(w, (a, b)):
        e["inventory"] = {"filters": [{"index": i+1, "name": it, "quality": "normal", "comparator": "="} for i in range(40)]}
    cnt = lambda it, n: [{"type": "item_count", "compare_type": "or", "condition": {"first_signal": {"type": "item", "name": it}, "constant": n, "comparator": ">="}}]
    out = [{"type": "empty", "compare_type": "or"}, INACT(wait)]
    p.sched[-1]["schedule"]["records"] = [{"station": src_a, "wait_conditions": cnt(a, na)}, {"station": src_b, "wait_conditions": cnt(b, nb)}, {"station": dst, "wait_conditions": out}]
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
