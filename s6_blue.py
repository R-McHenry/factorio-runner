"""Stage 6: blue works. Metals come to c 207 N, plastic, sulfur and steel to c 239 N; a steel works at c 233 S (iron in) and c 265 S (steel out)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s5_oil import *
BL_METAL = dict(c=207, side="n", end=8, name="Blue works metals"); BL_GOODS = dict(c=239, side="n", end=8, name="Blue works goods")
ST_IN = dict(c=233, side="s", end=98, name="Steel works"); ST_OUT = dict(c=265, side="s", end=98, name="Steel")
def stubs6(which=(BL_METAL, BL_GOODS, ST_IN, ST_OUT)):
    p = Plan("stubs 6")
    for s in which: r = stub(p, s["c"], s["side"], s["name"]); assert r["end"] == s["end"], (r, s)
    return p
def blue_plats():
    p = Plan("blue platforms")
    unload(p, BL_METAL, True, "iron-plate", belt_to=-3); unload(p, BL_METAL, False, "copper-plate", belt_to=-3)
    # west side of the goods stub: sulfur from the far wagon's slots, plastic from the near one's; they meet on x 234, one lane each
    q = Plat(BL_GOODS, True)
    for slots, pole, it in ((W1, 11, "plastic-bar"), (W2, 18, "sulfur")):
        for t in slots: p.ins(*q.at(1, t), W, **fl(it)); p.chest(*q.at(2, t)); p.ins(*q.at(3, t), W)
        p.add("medium-electric-pole", *q.at(2, pole))
    p.belt([(234, 29), (234, 22), (233, 22), (233, 7)]); p.cells.pop((233, 7)); p.ents.pop(); p.add("transport-belt", 233, 7, E)
    p.belt([(234, 21), (234, 9), (235, 9), (235, 7)]); p.cells.pop((235, 7)); p.ents.pop(); p.add("transport-belt", 235, 7, W)
    p.belt([(234, 7), (234, 5)])
    unload(p, BL_GOODS, False, "steel-plate", belt_to=-3)
    return p
def steel_works():
    p = smelt_pair(ST_IN, ST_OUT, "iron-plate", ("w",), "steel works"); return p
def ore_times(sec=100, load=240):
    """ore trains stand at a smelter for no longer than sec, so that the coal train gets its turn; at the mine till full or no hand moves"""
    return lua(f"""local n=0 for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group=='Iron ore' or s.group=='Copper ore' then
      local r=s.get_records() local m,u=r[1].station,r[2].station for i=#r,1,-1 do s.remove_record({{schedule_index=i}}) end
      s.add_record{{station=m,wait_conditions={{{{type='full',compare_type='or'}},{{type='inactivity',compare_type='or',ticks=900}},{{type='time',compare_type='or',ticks={load*60}}}}}}}
      s.add_record{{station=u,wait_conditions={{{{type='empty',compare_type='or'}},{{type='inactivity',compare_type='or',ticks=300}},{{type='time',compare_type='or',ticks={sec*60}}}}}}}
      s.go_to_station(1) n=n+1 end end P('ore calls',n)""")
def quick_load(st, wests=(True,)):
    """the hands from chest to wagon become fast ones"""
    for w in wests:
        q = Plat(st, w)
        for t in W1+W2: x, y = q.at(1, t); fk("upgrade", f"@{x},{y}", "inserter", "fast-inserter")
def blue_belt():
    """blue packs to the labs' second belt"""
    p = Plan("blue packs"); p.belt([(195, -47), (186, -47), (186, -45)]); return p
CNT = lambda it, n: {"type": "item_count", "compare_type": "or", "condition": {"first_signal": {"type": "item", "name": it}, "constant": n, "comparator": ">="}}
TIME = lambda sec: {"type": "time", "compare_type": "or", "ticks": sec*60}
EMPTY = [{"type": "empty", "compare_type": "or"}, INACT(15), TIME(150)]
def refuel(n=20, below=5):
    """coal is called for every locomotive that holds less than `below`, and the spider carries it to those that stand still"""
    L = jl(f"""R={{}} for _,t in pairs(game.train_manager.get_trains{{}}) do for _,m in pairs{{t.locomotives.front_movers,t.locomotives.back_movers}} do for _,l in pairs(m) do
      if t.speed==0 and l.get_fuel_inventory().get_item_count()<{below} then for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=l.position,radius=2}}) do q.destroy() end
      S.create_entity{{name='item-request-proxy',position=l.position,force=F,target=l,modules={{{{id={{name='coal'}},items={{in_inventory={{{{inventory=defines.inventory.fuel,stack=0,count={n}}}}}}}}}}}}} R[#R+1]={{l.position.x,l.position.y}} end end end end""") or []
    print("  to refuel", L)
    if L:
        go((20, 3)); ask(coal=60, **{"construction-robot": 20}); run(900)
        for x, y in L: go((x+3, y)); run(900)
def simple(p, st, item, src, dst, group, n=4000, sec=150):
    """a train of one item: waits at src for n or sec, at dst till empty or sec"""
    train(p, st, item, src, dst, group=group)
    p.sched[-1]["schedule"]["records"] = [{"station": src, "wait_conditions": [CNT(item, n), {"type": "full", "compare_type": "or"}, TIME(sec)]}, {"station": dst, "wait_conditions": EMPTY}]
def trains6():
    p = Plan("trains 6")
    mixed(p, BL_METAL, "iron-plate", "copper-plate", "Iron", "Copper", BL_METAL["name"], 2000, 2000, group="Plates to blue")
    r = p.sched[-1]["schedule"]["records"]
    for i in (0, 1): r[i]["wait_conditions"].append(TIME(150))
    r[2]["wait_conditions"] = EMPTY
    n0 = len(p.ents)
    simple(p, OIL_OUT, "plastic-bar", "Oil goods", BL_GOODS["name"], "Oil goods", 1000, 120)
    for e in p.ents[n0:]:
        if e["name"] == "cargo-wagon":
            e["inventory"] = {"filters": [{"index": i+1, "name": "plastic-bar" if i < 20 else "sulfur", "quality": "normal", "comparator": "="} for i in range(40)]}
    simple(p, ST_IN, "iron-plate", "Iron", ST_IN["name"], "Iron to steel", 4000)
    simple(p, ST_OUT, "steel-plate", "Steel", BL_GOODS["name"], "Steel", 1000)
    return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
