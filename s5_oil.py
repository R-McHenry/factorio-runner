"""Stage 5: the oil works' two stubs (coal in at c 111 N, plastic and sulfur out at c 143 N) and their trains."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s4_redgreen import *
OIL_IN = dict(c=111, side="n", end=8, name="Oil works"); OIL_OUT = dict(c=143, side="n", end=8, name="Oil goods")
def stubs5(which=(OIL_IN, OIL_OUT)):
    p = Plan("stubs 5")
    for s in which: r = stub(p, s["c"], s["side"], s["name"]); assert r["end"] == s["end"], (r, s)
    return p
def plats5():
    p = Plan("oil platforms")
    q = unload(p, OIL_IN, True, "coal", belt_to=-1)
    for e in p.ents:
        if e["name"] == "wooden-chest": e["bar"] = 8
    load(p, OIL_OUT, True); load(p, OIL_OUT, False)
    p.belt([(138, 7), (138, 28)]); p.belt([(147, 7), (147, 28)])
    return p
def twin(p, st, a, b, src, dst, group, fuel=("coal", 20), full=60):
    """one wagon for a, one for b, one source, one goal"""
    n0 = len(p.ents); train(p, st, a, src, dst, group=group, fuel=fuel)
    for e, it in zip([e for e in p.ents[n0:] if e["name"] == "cargo-wagon"], (a, b)):
        e["inventory"] = {"filters": [{"index": i+1, "name": it, "quality": "normal", "comparator": "="} for i in range(40)]}
    p.sched[-1]["schedule"]["records"] = [{"station": src, "wait_conditions": [{"type": "full", "compare_type": "or"}, {"type": "time", "compare_type": "or", "ticks": full*60}]},
        {"station": dst, "wait_conditions": [{"type": "empty", "compare_type": "or"}, INACT(15)]}]
    return p
def coal_calls(names, sec=110):
    """the coal train's round: the mine, then each name for no longer than sec"""
    L = "{" + ",".join(f"'{n}'" for n in names) + "}"
    return lua(f"""for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group=='Coal' then local r=s.get_records()
      for i=#r,1,-1 do if r[i].station~='Coal mine' then s.remove_record({{schedule_index=i}}) end end
      for _,n in pairs({L}) do s.add_record{{station=n,wait_conditions={{{{type='time',compare_type='or',ticks={sec*60}}},{{type='inactivity',compare_type='or',ticks=300}}}}}} end P('coal calls',#s.get_records()) break end end""")
def plate_calls(group="Plates to red-green", a=("Iron", "iron-plate", 3000), b=("Copper", "copper-plate", 1500), dst="Red-green works", sec=90):
    """a mixed train waits for its fill, but no longer than sec at a source"""
    c = lambda q: f"{{station='{q[0]}',wait_conditions={{{{type='item_count',compare_type='or',condition={{first_signal={{type='item',name='{q[1]}'}},constant={q[2]},comparator='>='}}}},{{type='time',compare_type='or',ticks={sec*60}}}}}}}"
    return lua(f"""for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group=='{group}' then
      local r=s.get_records() for i=#r,1,-1 do s.remove_record({{schedule_index=i}}) end
      s.add_record({c(a)}) s.add_record({c(b)}) s.add_record{{station='{dst}',wait_conditions={{{{type='empty',compare_type='or'}},{{type='inactivity',compare_type='or',ticks=1200}}}}}}
      s.go_to_station({3}) P('calls',#s.get_records()) break end end""")
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
