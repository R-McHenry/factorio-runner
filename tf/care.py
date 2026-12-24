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
def trains():
    """every train: where it goes, what it does, what it holds; and what lies at the stations"""
    st = {0: "on the way", 1: "no schedule", 2: "no path", 3: "arriving", 4: "at signal wait", 5: "signal", 6: "waits", 7: "manual", 8: "manual", 9: "dest full"}
    for g, s, t, c, x, y in sorted(jl("""R={} for _,t in pairs(game.train_manager.get_trains{}) do local c={} for _,x in pairs(t.get_contents()) do c[x.name]=x.count end for n,a in pairs(t.get_fluid_contents()) do c[n]=math.floor(a) end
     local s=t.get_schedule() local r=s.get_record{schedule_index=s.current} R[#R+1]={s.group or '-',r and r.station or '?',t.state,c,math.floor(t.front_stock.position.x),math.floor(t.front_stock.position.y)} end"""), key=str): print(f"   {g:20s} -> {s:18s} {st.get(t, t)} {c} at {x},{y}")
def stations():
    q = """R={} for _,e in pairs(S.find_entities_filtered{name='train-stop'}) do if e.backer_name~='Depot' then local n=e.position.y<53 local y0=n and e.position.y or e.position.y-32 local b={} for _,c in pairs(S.find_entities_filtered{type={'container','logistic-container'},area={{e.position.x-6,y0},{e.position.x+6,y0+32}}}) do for _,i in pairs(c.get_inventory(1).get_contents()) do b[i.name]=(b[i.name] or 0)+i.count end end R[#R+1]={e.backer_name,b,e.trains_limit,e.trains_count} end end"""
    for n, b, l, c in sorted(jl(q), key=lambda r: r[0]): print(f"   {n:18s} limit {l} trains {c} {b}")
def bring(x, y, items, inv="crafter_input"):
    """robots put items straight into the machine on tile x,y, topping up to the counts given {item: (slot, count)}"""
    L = ",".join(f"{{'{k}',{s},{n}}}" for k, (s, n) in items.items())
    return lua(f"""local e=S.find_entities_filtered{{position={{{x+.5},{y+.5}}},force=F,type={{'assembling-machine','furnace','lab','rocket-silo'}}}}[1] if not e then P('no machine') return end
      for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=1}}) do q.destroy() end local m={{}}
      for _,r in pairs{{{L}}} do local c=e.get_inventory(defines.inventory.{inv}).get_item_count(r[1]) if c<r[3] then m[#m+1]={{id={{name=r[1]}},items={{in_inventory={{{{inventory=defines.inventory.{inv},stack=r[2],count=r[3]-c}}}}}}}} end end
      if #m>0 then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules=m}} end P('asked',#m)""")
def staff(x, y, items):
    """robots carry new robots into the roboport at x,y: {robot: how many more}"""
    m = ",".join(f"{{id={{name='{k}'}},items={{in_inventory={{{{inventory=defines.inventory.roboport_robot,stack={i+3},count={n}}}}}}}}}" for i, (k, n) in enumerate(items.items()))
    return lua(f"local e=S.find_entities_filtered{{name='roboport',position={{{x},{y}}},radius=3}}[1] if not e then P('no port') return end S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{m}}}}} P('asked')")
FILT = {"Steel": ["steel-plate"], "West plates": ["iron-plate", "copper-plate"], "Iron to steel": ["iron-plate"], "Plates to blue": ["iron-plate", "copper-plate"], "Plates to red-green": ["iron-plate"],
        "Oil goods": ["plastic-bar", "sulfur"], "Iron ore": ["iron-ore"], "Copper ore": ["copper-ore"]}
def wagon_filters():
    """each wagon's slots take only the train's own goods, so a stop for fuel does not fill it with coal"""
    for g, L in FILT.items():
        q = "{" + ",".join(f"'{i}'" for i in L) + "}"
        print("  ", g, lua(f"local n=0 local L={q} for _,t in pairs(game.train_manager.get_trains{{}}) do if t.get_schedule().group=='{g}' then for w,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do local it=#L==1 and L[1] or L[(k<=#i/2) and 1 or 2] if i.set_filter(k,it) then n=n+1 end end end end end P(n)"))
def feed(x, y, items):
    """robots fill a plain chest on tile x,y up to {item: count}: a stand-in for a requester chest, asked anew each time"""
    L = ",".join(f"{{'{k}',{n}}}" for k, n in items.items())
    return lua(f"""local e=S.find_entities_filtered{{position={{{x+.5},{y+.5}}},force=F,type={{'container','logistic-container'}}}}[1] if not e then P('no chest') return end
      for _,q in pairs(S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=1}}) do q.destroy() end local inv=e.get_inventory(defines.inventory.chest) local m={{}} local free={{}}
      for i=1,#inv do if not inv[i].valid_for_read then free[#free+1]=i-1 end end local f=1
      for _,r in pairs{{{L}}} do local c=inv.get_item_count(r[1]) local z=prototypes.item[r[1]].stack_size local need=r[2]-c local at={{}} while need>0 and free[f] do local k=math.min(need,z) at[#at+1]={{inventory=defines.inventory.chest,stack=free[f],count=k}} f=f+1 need=need-k end if #at>0 then m[#m+1]={{id={{name=r[1]}},items={{in_inventory=at}}}} end end
      if #m>0 then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules=m}} end P('asked',#m)""")
def engines():
    """every train: group, state, where it goes, and both engines' coal / rocket fuel and place"""
    for r in jl("R={} for _,t in pairs(game.train_manager.get_trains{}) do local s=t.get_schedule() local r={s.group,t.state,s.get_records()[s.current].station} for _,l in pairs(t.carriages) do if l.type=='locomotive' then local f=l.get_fuel_inventory() r[#r+1]='c'..f.get_item_count('coal')..' r'..f.get_item_count('rocket-fuel')..' @'..math.floor(l.position.x)..','..math.floor(l.position.y) end end R[#R+1]=r end"): print("  ", r)
