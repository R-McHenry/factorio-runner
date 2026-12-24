"""Stage 3: the line goes west to the near copper; copper smelter (c 169 in, c 201 out); second half of the iron smelter."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s2_rail import *
from spider import *
XW = -50
CU_MINE = dict(c=-33, side="n", end=8, name="Cu mine")
CU_IN = dict(c=169, side="s", end=98, name="Cu smelter"); CU_OUT = dict(c=201, side="s", end=98, name="Copper")
def old_west_end():
    """the teardrop at x 54 and its signals go: ordered out piece by piece, only what the old end laid"""
    p = Plan("old end"); e = p.track(X0, YW, 12, "L2S11R10"); p.signal(e[0]); p.signal(e[14])
    n = 0
    for q in p.ents:
        n += int(lua(f"local k=0 for _,e in pairs(S.find_entities_filtered{{name='{q['name']}',position={{{q['position']['x']},{q['position']['y']}}},radius=0.2}}) do if e.direction=={q.get('direction', 0)} and e.order_deconstruction(F) then k=k+1 end end P(k)"))
    print("  ordered out", n, "of", len(p.ents))
def track3():
    p = Plan("line west"); main(p, XW, X0)
    e = p.track(XW, YW, 12, "L2S11R10"); p.signal(e[0]); p.signal(e[14])
    p.track(e[-1][0], YE, 4, f"S{(XW-e[-1][0])//2}")
    for x in (24, 54): p.signal((x, YE, 4)); p.signal((x, YW, 12))
    return p
def stubs3():
    p = Plan("stubs 3")
    for s in (CU_MINE, CU_IN, CU_OUT): r = stub(p, s["c"], s["side"], s["name"]); assert r["end"] == s["end"], (r, s)
    return p
def mine_cu():
    p = Plan("copper load")
    for x in (-57, -54, -50, -47, -43): p.add(DR, x, 23, S); p.add(DR, x, 27, N)
    p.belt([(-57, 26), (-39, 26), (-39, 14), (-38, 14), (-38, 29)])
    poles(p, [(-51, 25), (-51, 27), (-44, 25), (-44, 27), (-37, 31), (-56, 30), (-56, 22)])
    load(p, CU_MINE, True); return p
def smelt_pair(inn, outt, ore, sides=("w",), name="smelter", hand="inserter", furnace="stone-furnace"):
    """a smelter behind stub inn, its plates loaded at stub outt, with the poles that join both to the big pole at (cin+15, 82)"""
    p = Plan(name); c, y0 = inn["c"], inn["end"]; c2 = outt["c"]
    for k in sides:
        unload(p, inn, k == "w", ore, coal=True); p.add("medium-electric-pole", c+(-4 if k == "w" else 3), y0)
    yb = smelter(p, inn, sides, furnace=furnace)
    if "w" in sides: p.belt([(c-10, y0+2), (c-10, yb), (c2-5, yb), (c2-5, 76)]); p.belt([(c, y0+2), (c, yb-1)])
    if "e" in sides:
        p.belt([(c+10, y0+2), (c+10, yb-2)]); p.ug(c+10, yb-1, c+10, yb+1); p.belt([(c+10, yb+2), (c+11, yb+2), (c+11, yb+1)])
    load(p, outt, True, hand=hand)
    if "e" not in sides: poles(p, [(c+2, 86), (c+2, 79)])       # the bridge from the pole at c+8 to the west platform
    p.add("big-electric-pole", c+15, 82); poles(p, [(c+8, 84), (c+24, 84)])
    return p
def power3():
    p = Plan("power 3"); big(p, [(184, 52)]); poles(p, [(-24, 28), (-30, 28)]) ; return p
def trains3():
    p = Plan("trains 3")
    train(p, CU_IN, "copper-ore", "Cu mine", "Cu smelter", cond=cond_load(0), group="Copper ore")
    for q in p.sched: q["schedule"]["records"][1]["wait_conditions"] = UN
    return p
def coal_round():
    """the coal train calls at the copper smelter too"""
    return lua("""for _,t in pairs(game.train_manager.get_trains{}) do local s=t.get_schedule() if s.group=='Coal' then local r=s.get_records() if #r==2 then
      s.add_record{station='Cu smelter',wait_conditions=r[2].wait_conditions} P('coal train calls at',#s.get_records(),'stations') end end end""")
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
