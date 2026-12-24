"""Finds what a plan drew that no longer stands, and sets only that as ghosts again"""
from bp import *
def mend(p, show=True):
    H = {(e["name"], e["position"]["x"], e["position"]["y"]) for e in p.ents}
    miss = set()
    ents = p.ents; L = list(ents)
    for i in range(0, len(L), 300):
        q = Plan("part"); q.ents = L[i:i+300]
        for s in q.missing(): n, c = s.split(" "); miss.add((n, c))
    keep = [e for e in ents if (e["name"], "%s,%s" % (("%.15g" % e["position"]["x"]), ("%.15g" % e["position"]["y"]))) in miss]
    # an upgraded hand stands under another name: that is no loss
    if keep:
        P = "{" + ",".join("{%g,%g}" % (e["position"]["x"], e["position"]["y"]) for e in keep) + "}"
        up = jl(f"R={{}} for i,q in pairs({P}) do for _,e in pairs(S.find_entities_filtered{{position=q,force=F,type={{'inserter','container','logistic-container'}}}}) do R[#R+1]=i end end") or []
        keep = [e for i, e in enumerate(keep) if i+1 not in up]
    p.ents = keep; p.sched = []; p.wires = []
    if show: print(f"  {p.name}: {len(keep)} missing", {n: sum(1 for e in keep if e['name'] == n) for n in {e['name'] for e in keep}})
    return p
