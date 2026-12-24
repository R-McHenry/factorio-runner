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
import ground
def join_nets(x0, y0, x1, y1, step=7):
    """medium poles, in a chain along the shortest gap, from each separate network in the box to the largest one"""
    done = 0
    P = jl(f"R={{}} for _,e in pairs(S.find_entities_filtered{{type='electric-pole',force=F,area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do R[#R+1]={{e.position.x,e.position.y,e.electric_network_id}} end") or []
    N = {}
    for x, y, n in P: N.setdefault(n, []).append((x, y))
    if len(N) < 2: print("  one network"); return 0
    cnt = jl("R={} for _,e in pairs(S.find_entities_filtered{type='electric-pole',force=F}) do local k=tostring(e.electric_network_id) R[k]=(R[k] or 0)+1 end")
    main = max(N, key=lambda n: cnt.get(str(n), 0)); have = list(N[main]); rest = [n for n in N if n != main]
    q = Plan("bridges")
    while rest:
        n = min(rest, key=lambda k: min(math.dist(a, b) for a in N[k] for b in have)); rest.remove(n)
        a, b = min(((a, b) for a in have for b in N[n]), key=lambda t: math.dist(*t)); D = math.dist(a, b); k = max(1, math.ceil(D/step) - (1 if D > step else 0))
        if D > step: k = math.ceil(D/step) - 1
        for i in range(1, k+1):
            tx, ty = a[0] + (b[0]-a[0])*i/(k+1), a[1] + (b[1]-a[1])*i/(k+1)
            for c in sorted(((int(math.floor(tx))+dx, int(math.floor(ty))+dy) for dx in range(-3, 4) for dy in range(-3, 4)), key=lambda c: math.dist((c[0]+.5, c[1]+.5), (tx, ty))):
                if c not in q.cells and ground.at(*c) == 0 and lua(f"P(S.can_place_entity{{name='medium-electric-pole',position={{{c[0]}+.5,{c[1]}+.5}},force=F}} and S.count_entities_filtered{{name='entity-ghost',position={{{c[0]}+.5,{c[1]}+.5}}}}==0)") == "true": q.add("medium-electric-pole", *c); done += 1; break
        have += N[n]
    q.place(); return done
def first(*ts):
    """puts these techs at the head of the research queue"""
    lua("local q={} local s={} for _,n in pairs{" + ",".join(f"'{t}'" for t in ts) + "} do if not F.technologies[n].researched then q[#q+1]=n s[n]=true end end for _,t in pairs(F.research_queue) do if not s[t.name] and #q<7 then q[#q+1]=t.name end end F.research_queue=q")
def feed_labs(item, each, box=(170, -50, 200, -20)):
    """robots carry packs into the labs themselves (an item request on each lab), topping up to `each`"""
    return lua(f"""local n=0 local slot for i,x in pairs(prototypes.entity.lab.lab_inputs) do if x=='{item}' then slot=i-1 end end
      for _,e in pairs(S.find_entities_filtered{{name='lab',force=F,area={{{{{box[0]},{box[1]}}},{{{box[2]},{box[3]}}}}}}}) do local c=e.get_inventory(defines.inventory.lab_input).get_item_count('{item}')
      for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=1}}) do q.destroy() end
      if c<{each}/2 then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='{item}'}},items={{in_inventory={{{{inventory=defines.inventory.lab_input,stack=slot,count={each}-c}}}}}}}}}}}} n=n+1 end end P('labs asking',n)""")
