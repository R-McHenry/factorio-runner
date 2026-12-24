"""Stage 12: gun posts at the places that were hit or lie outermost. After the first raid (game minute ~570) cost the far copper mine."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s11_west_oil import *
from war import *
POSTS = {"iron smelter": [(94, 104), (94, 107), (94, 110)], "steel": [(217, 104), (217, 107)], "copper smelter": [(155, 104), (155, 107)],
         "red-green": [(166, -16), (166, -19), (166, -22)], "blue": [(210, -52), (213, -52), (216, -52)], "home north": [(2, -22), (5, -22), (8, -22)],
         "copper mine": [(-62, 22), (-62, 25), (-62, 28)], "iron near": [(-22, 78), (-22, 81)], "iron mine": [(278, -58), (278, -55)]}
def posts(names, mags=10):
    for n in names: post(POSTS[n], mags, n)
def raise_dead():
    """how many pieces stand as ghosts because they died, by place"""
    return jl("R={} for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do local k=math.floor(e.position.x/50)*50 ..','..math.floor(e.position.y/50)*50 R[k]=(R[k] or 0)+1 end")
def send(group, station):
    """a train goes to that station of its round now"""
    return lua(f"for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group=='{group}' then for i,r in pairs(s.get_records()) do if r.station=='{station}' then s.go_to_station(i) P('sent',t.id,i) break end end break end end")
def fast_pod(cx, cy, mach, extra=None):
    """a pod of better assemblers with fast hands: mach {side: (recipe, keep)}. Each machine's own hand puts into a provider chest beyond it"""
    req = {}
    for r, n in mach.values():
        for k, v in REC[r]["i"].items(): req[k] = max(req.get(k, 0), min(4*v, 200))
    req.update(extra or {})
    p = Plan("fast pod"); D = {"N": (0, -1, N), "E": (1, 0, E), "S": (0, 1, S), "W": (-1, 0, W)}
    p.chest(cx, cy, "requester-chest", req=req)
    for s_, (r, n) in mach.items():
        dx, dy, d = D[s_]
        p.ins(cx+dx, cy+dy, d, "fast-inserter"); p.asm(cx+3*dx-1, cy+3*dy-1, r, "assembling-machine-2")
        p.ins(cx+5*dx, cy+5*dy, d, "fast-inserter", **K(r, n)); p.chest(cx+6*dx, cy+6*dy, "passive-provider-chest")
    poles(p, [(cx+2, cy-2), (cx-2, cy+2), (cx+5, cy-1), (cx-5, cy+1)]); return p
def calls(group, recs, now=None):
    """rewrites a group's round. recs: [(station, {item: count} or 'empty' or 'full', seconds or None)]"""
    out = []
    for st, what, sec in recs:
        w = []
        if what == "empty": w += ["{type='empty',compare_type='or'}", "{type='inactivity',compare_type='or',ticks=600}"]
        elif what == "full": w += ["{type='full',compare_type='or'}", "{type='inactivity',compare_type='or',ticks=900}"]
        else: w += [f"{{type='item_count',compare_type='and',condition={{first_signal={{type='item',name='{i}'}},constant={n},comparator='>='}}}}" for i, n in what.items()]
        if sec: w.append(f"{{type='time',compare_type='or',ticks={sec*60}}}")
        out.append(f"s.add_record{{station='{st}',wait_conditions={{{','.join(w)}}}}}")
    r = lua(f"for _,t in pairs(game.train_manager.get_trains{{}}) do local s=t.get_schedule() if s.group=='{group}' then for i=#s.get_records(),1,-1 do s.remove_record({{schedule_index=i}}) end {' '.join(out)} P('{group}',#s.get_records()) break end end")
    if now: send(group, now)
    return r
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
