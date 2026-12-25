"""Robot-fed workshops: one requester chest feeds four machines round it, two chests take what they make."""
from bp import *
def limit(item, n):  # a hand that works only while the network holds fewer than n
    return dict(connect_to_logistic_network=True, logistic_condition=dict(first_signal=dict(name=item, type='item'), constant=n, comparator='<'))
def reqs(d): return dict(sections=[dict(index=1, filters=[dict(index=i+1, name=k, quality='normal', comparator='=', count=v) for i, (k, v) in enumerate(d.items())])])
def product(r): return {'copper-cable': 'copper-cable'}.get(r, r)
def cluster(L, cx, cy, recipes, requests, limits, am='assembling-machine-1', chest='passive-provider-chest', hand='inserter', chests=(True, True)):
    """recipes: [right, top, left, bottom]; limits: the stock each stops at (0: no limit)."""
    L.at('requester-chest', cx, cy, request_filters=reqs(requests))
    P = [(1,0,E,2,-1, 3,-2,S), (0,-1,N,-1,-4, 2,-3,W), (-1,0,W,-4,-1, -3,2,N), (0,1,S,-1,2, -2,3,E)]
    # hands: direction is where they pick up from
    inn = [W, S, E, N]
    for k, (ix, iy, _, ax, ay, ox, oy, od) in enumerate(P):
        if recipes[k] is None: continue
        L.at(hand, cx+ix, cy+iy, d=inn[k])
        a = am if isinstance(am, str) else am[k]
        L.at(a, cx+ax, cy+ay, 3, 3, recipe=recipes[k])
        kw = {}
        if limits[k]: kw = dict(control_behavior=limit(product(recipes[k]), limits[k]))
        L.at(hand, cx+ox, cy+oy, d=od, **kw)
    if chests[0] and (recipes[0] or recipes[1]): L.at(chest, cx+3, cy-3)
    if chests[1] and (recipes[2] or recipes[3]): L.at(chest, cx-3, cy+3)
def smelter(L, cx, cy, ore, n=20, coal=5, plate=None, lim=0):
    L.at('requester-chest', cx, cy, request_filters=reqs({ore: n, 'coal': coal}))
    for ix, iy, d, fx, fy, ox, oy, od in [(1,0,W,2,0,3,-1,S), (0,-1,S,0,-3,2,-2,W), (-1,0,E,-3,-1,-3,1,N), (0,1,N,-1,2,-2,2,E)]:
        L.at('inserter', cx+ix, cy+iy, d=d); L.at('stone-furnace', cx+fx, cy+fy, 2, 2); L.at('inserter', cx+ox, cy+oy, d=od)
    for x, y in ((3,-2), (-3,2)): L.at('storage-chest', cx+x, cy+y)
def stands(g, box=None, kind='medium-electric-pole'):
    """poles that stand (centres) and the cells taken by what stands or is ordered"""
    import json
    a = 'area={{%d,%d},{%d,%d}},' % box if box else ''
    t = json.loads(g.lua("""local P,C={},{} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{%sforce='player'}) do local n=e.name=='entity-ghost' and e.ghost_name or e.name
 local pr=prototypes.entity[n] if n~='spidertron' and pr.type~='construction-robot' and pr.type~='logistic-robot' and next(pr.collision_mask.layers) then
 if pr.type=='electric-pole' then P[#P+1]={e.position.x,e.position.y,n} end
 local b=e.bounding_box C[#C+1]={math.floor(b.left_top.x),math.floor(b.left_top.y),math.ceil(b.right_bottom.x)-1,math.ceil(b.right_bottom.y)-1} end end rcon.print(helpers.table_to_json({P=P,C=C}))""" % a))
    cells = {(x, y) for x0, y0, x1, y1 in t['C'] for x in range(x0, x1+1) for y in range(y0, y1+1)}
    import os
    if os.path.exists('challenge/reserved.json'): cells |= {tuple(c) for c in json.load(open('challenge/reserved.json'))}      # what the city's drawing needs (lib/reserve.py)
    return [tuple(p) for p in t['P']], cells
AUTO = """-- every pole joined to what it can reach on another net, as a player's hand does
local s=game.surfaces.nauvis local ps=s.find_entities_filtered{type='electric-pole',force='player'} local n=0
for _,p in pairs(ps) do local r=prototypes.entity[p.name].get_max_wire_distance(p.quality) for _,q in pairs(s.find_entities_filtered{type='electric-pole',force='player',position=p.position,radius=r}) do
 if q~=p and q.electric_network_id~=p.electric_network_id then local a,b=p.get_wire_connector(defines.wire_connector_id.pole_copper,true),q.get_wire_connector(defines.wire_connector_id.pole_copper,true)
  if a.can_wire_reach(b) and a.connect_to(b) then n=n+1 end end end end
local N={} for _,p in pairs(ps) do N[p.electric_network_id]=(N[p.electric_network_id] or 0)+1 end local t='' for k,v in pairs(N) do t=t..' '..v end
rcon.print('joined '..n..' nets'..t)"""
def autowire(g): return g.lua(AUTO).strip()
def lay(g, L, kind='medium-electric-pole', pole=True, off=(), **kw):
    """poles for L joined to what stands, then the paste"""
    P, C = stands(g); C = C | KEEP; xs=[c[0] for c in L.occ]; ys=[c[1] for c in L.occ]
    hit = [c for c in L.occ if c in C and c not in KEEP]
    if hit: print('ON WHAT STANDS', hit[:8], len(hit))
    if pole:
        r = 34 if any(p[2].startswith('big') for p in P) else 40
        near = [p for p in P if min(xs)-r < p[0] < max(xs)+r and min(ys)-r < p[1] < max(ys)+r]
        poles(L, kind, off=set(off) | C, standing=near)
        print('unpowered', L.unpowered[:4], 'pole parts', L.pole_parts)
    print('clash', L.clash[:5], L.bill()); r = L.paste(g, **kw); print(r); return r
def have(g, *items):
    t = ','.join(f"'{i}'" for i in items)
    r = g.lua("local n=game.surfaces.nauvis.find_logistic_network_by_position({8,8},'player') local o={} for _,i in ipairs{%s} do o[#o+1]=n and n.get_item_count(i) or 0 end rcon.print(table.concat(o,' '))" % t)
    return [int(x) for x in r.split()]
def until(g, cond, limit=20, step=.5):
    """time moves until cond() or `limit` minutes; says whether it came true"""
    t = 0
    while t < limit:
        if cond(): return True
        g.run_to(g.tick() + int(step*3600), wait_s=300); t += step
    ok = bool(cond())
    if not ok: print('NOT REACHED in', limit, 'min')
    return ok
def known(g, t): return g.lua(f"rcon.print(tostring(game.forces.player.technologies['{t}'].researched))").strip() == 'true'
def ghosts(g, name=None):
    f = f",ghost_name='{name}'" if name else ''
    return int(g.lua("rcon.print(#game.surfaces.nauvis.find_entities_filtered{name='entity-ghost'%s})" % f))
def bridge(g, rounds=6, box=None, kind='medium-electric-pole'):
    """poles added until every pole standing is one net (after robots built them)"""
    import json, math
    for _ in range(rounds):
        autowire(g)
        t = json.loads(g.lua("local o={} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{type='electric-pole',force='player',to_be_deconstructed=false}) do o[#o+1]={p.position.x,p.position.y,p.name,p.electric_network_id} end rcon.print(helpers.table_to_json(o))"))
        nets = {}
        for p in t: nets.setdefault(p[3], []).append(p)
        if len(nets) <= 1: return 'one net'
        big = max(nets.values(), key=len); L = Layout()
        P, C = stands(g); from ground import water; W_ = water()
        for ps in nets.values():
            if ps is big: continue
            a, b = min(((a, b) for a in big for b in ps), key=lambda ab: math.dist(ab[0][:2], ab[1][:2]))
            r = POLE[kind][1]; cur = a
            if math.dist(a[:2], b[:2]) > 45: continue      # far: feed() is for that
            while math.dist(cur[:2], b[:2]) > min(r, POLE[b[2]][1]):
                opt = [(x, y) for x in range(int(cur[0])-9, int(cur[0])+10) for y in range(int(cur[1])-9, int(cur[1])+10) if (x, y) not in C and (x, y) not in W_ and (x, y) not in KEEP and math.dist((x+.5, y+.5), cur[:2]) <= min(r, POLE[cur[2]][1])]
                n = min(opt, key=lambda c: math.dist((c[0]+.5, c[1]+.5), b[:2])); L.at(kind, *n); cur = (n[0]+.5, n[1]+.5, kind); C.add(n)
        L.paste(g); run2(g, .7)
    return f'{len(nets)} nets left'
def run2(g, m): g.run_to(g.tick()+int(m*3600), wait_s=300)
#: corridors no pole may stand on
KEEP = {(-37, y) for y in range(-40, 58)} | {(-36, y) for y in range(-40, 58)} | {(-39, y) for y in range(-10, 90)} | {(x, 57) for x in range(-37, 45)} 
def evict(g, L, names=('medium-electric-pole', 'small-electric-pole')):
    """poles standing where L will stand are ordered out; run a little time, then lay, then bridge"""
    import json
    t = json.loads(g.lua("local o={} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{type='electric-pole',force='player'}) do o[#o+1]={math.floor(p.position.x),math.floor(p.position.y)} end rcon.print(helpers.table_to_json(o))"))
    n = 0
    for x, y in t:
        if (x, y) in L.occ: g.lua(f"for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{{type='electric-pole',area={{{{{x}+.1,{y}+.1}},{{{x}+.9,{y}+.9}}}}}}) do p.order_deconstruction('player') end"); n += 1
    if n: run2(g, .5)
    return n
def dark(g):
    """what stands and has no power line at all"""
    import json
    return json.loads(g.lua("""local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player'}) do if e.name~='entity-ghost' and e.prototype.electric_energy_source_prototype and not e.is_connected_to_electric_network() then o[#o+1]={e.name,e.position.x,e.position.y} end end rcon.print(helpers.table_to_json(o))"""))
def light(g):
    """poles for everything dark, a block's worth at a time"""
    D = dark(g)
    if not D: return 'none dark'
    K = {}
    for d in D: K.setdefault((int(d[1]-137)//96, int(d[2]+95)//96), []).append(d)
    P, C = stands(g); r = [_light(g, k, P, C) for k in K.values()]
    return f'{len(D)} dark in {len(K)} blocks, poles '+' '.join(r)
def _light(g, D, P, C):
    L = Layout()
    for n, x, y in D: L.ents.append(dict(name=n, position=dict(x=x, y=y), entity_number=len(L.ents)+1))
    xs=[d[1] for d in D]; ys=[d[2] for d in D]
    near = [p for p in P if min(xs)-40 < p[0] < max(xs)+40 and min(ys)-40 < p[1] < max(ys)+40]
    M = Layout(); num = len(near)
    poles(L, 'medium-electric-pole', off=C | KEEP, standing=near, box=(int(min(xs))-12, int(min(ys))-12, int(max(xs))+12, int(max(ys))+12))
    keep = [e for e in L.ents if 'pole' in e['name']]
    M.ents = keep; M.wires = L.wires
    for e in keep: e['entity_number'] = e['entity_number']
    new = [e for e in keep if (e['position']['x'], e['position']['y']) not in {(p[0], p[1]) for p in near}]
    M.paste(g); return str(len(new))
ORDER = """refined-flammables-4 weapon-shooting-speed-6 laser-weapons-damage-5 logistic-system worker-robots-speed-5 mining-productivity-3 inserter-capacity-bonus-7 steel-plate-productivity braking-force-5 braking-force-6 physical-projectile-damage-5 worker-robots-speed-4 research-speed-6 mining-productivity-3 inserter-capacity-bonus-6 steel-plate-productivity braking-force-4 worker-robots-speed-3 worker-robots-storage-3 research-speed-6 mining-productivity-3 steel-plate-productivity inserter-capacity-bonus-5 braking-force-3 flamethrower refined-flammables-1 refined-flammables-2 refined-flammables-3 worker-robots-storage-2 effect-transmission inserter-capacity-bonus-4 logistics-3 automation-3 research-speed-5 mining-productivity-3 inserter-capacity-bonus-5 braking-force-3 steel-plate-productivity inserter-capacity-bonus-6 braking-force-4 nuclear-fuel-reprocessing quality-module elevated-rail braking-force-5 military-science-pack physical-projectile-damage-3 weapon-shooting-speed-3 laser-turret physical-projectile-damage-4 weapon-shooting-speed-4 military-3 physical-projectile-damage-5 weapon-shooting-speed-5 laser-weapons-damage-1 laser-weapons-damage-2 laser-weapons-damage-3 laser-weapons-damage-4 laser-weapons-speed-1 laser-weapons-speed-2 automation logistics logistic-science-pack fast-inserter automation-2 logistics-2 engine electric-energy-distribution-1 railway fluid-handling oil-gathering
automated-rail-transportation advanced-material-processing plastics sulfur-processing advanced-circuit chemical-science-pack
advanced-oil-processing lubricant electric-engine battery robotics construction-robotics logistic-robotics electric-energy-distribution-2 bulk-inserter inserter-capacity-bonus-1 worker-robots-storage-1 worker-robots-speed-2
advanced-material-processing-2 research-speed-1 research-speed-2 circuit-network fluid-wagon solar-energy electric-energy-accumulators concrete modules productivity-module mining-productivity-1 flammables landfill
low-density-structure processing-unit production-science-pack utility-science-pack inserter-capacity-bonus-2 mining-productivity-2 research-speed-3 research-speed-4 braking-force-1 braking-force-2
gun-turret military stone-wall physical-projectile-damage-1 weapon-shooting-speed-1 military-2 physical-projectile-damage-2 weapon-shooting-speed-2 radar steel-axe toolbelt speed-module efficiency-module
rocket-fuel inserter-capacity-bonus-3 laser uranium-mining rocket-silo research-speed-5 steel-plate-productivity-1""".split()
MIL=("laser","physical","weapon-shooting","refined","defender","military","stronger","artillery")
def queue(g):
    """the research list, kept full (the game's queue holds seven); what cannot be queued yet is passed over"""
    return g.lua("""local F=game.forces.player local o={} for _,n in ipairs{%s} do if #F.research_queue>=7 then break end local t=F.technologies[n]
 if not t then rcon.print('no '..n) elseif not t.researched and t.enabled then local q=false for _,x in pairs(F.research_queue) do if x==t then q=true end end
 if not q and not t.prototype.research_trigger and F.add_research(n) then o[#o+1]=n end end end rcon.print(table.concat(o,' '))""" % ','.join(f"'{t}'" for t in ORDER if have(g,'military-science-pack')[0]>200 or not t.startswith(MIL))).strip()

def prune(g, kind='medium-electric-pole'):
    """poles that light nothing alone and that no net hangs on, ordered out"""
    import json, math
    t = json.loads(g.lua("""local o,q={},{} for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{type='electric-pole',force='player'}) do o[#o+1]={p.position.x,p.position.y,p.name} end
 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player'}) do local n=e.name=='entity-ghost' and e.ghost_name or e.name if prototypes.entity[n].electric_energy_source_prototype then local b=e.bounding_box q[#q+1]={(b.left_top.x+b.right_bottom.x)/2,(b.left_top.y+b.right_bottom.y)/2,(b.right_bottom.x-b.left_top.x)/2,(b.right_bottom.y-b.left_top.y)/2} end end
 rcon.print(helpers.table_to_json{o=o,q=q})"""))
    P = t['o']; Q = t['q']; sup = [[] for _ in Q]
    cell = {}
    for i, q in enumerate(Q): cell.setdefault((int(q[0])//16, int(q[1])//16), []).append(i)
    serves = []
    for k, p in enumerate(P):
        a = POLE[p[2]][0]; s = []
        for cx in range(int(p[0])//16-1, int(p[0])//16+2):
            for cy in range(int(p[1])//16-1, int(p[1])//16+2):
                for i in cell.get((cx, cy), ()):
                    q = Q[i]
                    if abs(p[0]-q[0]) < a+q[2]-.05 and abs(p[1]-q[1]) < a+q[3]-.05: s.append(i); sup[i].append(k)
        serves.append(s)
    adj = [[j for j, q in enumerate(P) if j != k and math.dist(p[:2], q[:2]) <= min(POLE[p[2]][1], POLE[q[2]][1])] for k, p in enumerate(P)]
    alive = [True]*len(P); out = []
    def linked(k):
        n = [j for j in adj[k] if alive[j]]
        if not n: return False
        seen = {n[0]}; st = [n[0]]; want = set(n) - {n[0]}
        while st and want:
            a = st.pop()
            for b in adj[a]:
                if alive[b] and b != k and b not in seen: seen.add(b); want.discard(b); st.append(b)
        return not want
    for k in sorted(range(len(P)), key=lambda k: len(serves[k])):
        if P[k][2] != kind: continue
        if all(sum(alive[j] for j in sup[i]) > 1 for i in serves[k]) and linked(k): alive[k] = False; out.append(P[k])
    for x, y, _ in out: g.lua(f"game.surfaces.nauvis.find_entities_filtered{{name='{kind}',position={{{x},{y}}}}}[1].order_deconstruction('player')")
    return len(out)

def requeue(g):
    """the list from its head again"""
    g.lua("local F=game.forces.player while F.current_research do F.cancel_current_research() end"); return queue(g)

def guard(g):
    """the power station's coal: a word when it runs low (it feeds everything, its own hands too)"""
    n = int(g.lua("local n=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{name={'iron-chest','requester-chest'},area={{137,-95},{233,-75}}}) do n=n+c.get_inventory(1).get_item_count('coal') end rcon.print(n)"))
    if n < 6000: print(f'!!! STEAM COAL LOW {n}', flush=True)
    return n
def feed(g):
    """dead roboports get a line of big poles from the nearest pole of the main net (a port must not wait for poles only it could build)"""
    import json, math
    t = json.loads(g.lua("""local s=game.surfaces.nauvis local c={} local P={} for _,p in pairs(s.find_entities_filtered{type='electric-pole',force='player'}) do local k=p.electric_network_id c[k]=(c[k] or 0)+1 P[#P+1]={p.position.x,p.position.y,k,p.name} end local b,bn=0 for k,v in pairs(c) do if v>b then b=v bn=k end end
 local R={} for _,r in pairs(s.find_entities_filtered{name='roboport',force='player'}) do if r.energy<1e6 then R[#R+1]={r.position.x,r.position.y} end end rcon.print(helpers.table_to_json({P=P,R=R,m=bn}))"""))
    if not t['R']: return 'no dead port'
    M = [p for p in t['P'] if p[2] == t['m'] and p[3] == 'big-electric-pole']; P, C = stands(g); L = Layout(); n = 0
    for r in t['R']:
        a = min(M, key=lambda p: math.dist(p[:2], r)); cur = a[:2]
        goal = min(((x, y) for x in range(int(r[0])-6, int(r[0])+6) for y in range(int(r[1])-6, int(r[1])+6) if all((x+i, y+j) not in C and (x+i, y+j) not in L.occ for i in (0, 1) for j in (0, 1)) and abs(x+1-r[0]) < 3.9 and abs(y+1-r[1]) < 3.9), key=lambda q: math.dist(q, cur), default=None)
        if goal is None: continue
        g_ = (goal[0]+1, goal[1]+1); k = 0
        while math.dist(cur, g_) > 29 and k < 9:
            u = [(g_[i]-cur[i])/math.dist(cur, g_) for i in (0, 1)]; q = (round(cur[0]+u[0]*27), round(cur[1]+u[1]*27))
            q = min(((x, y) for x in range(q[0]-5, q[0]+5) for y in range(q[1]-5, q[1]+5) if all((x-1+i, y-1+j) not in C and (x-1+i, y-1+j) not in L.occ for i in (0, 1) for j in (0, 1)) and math.dist((x, y), cur) <= 29.5), key=lambda c: math.dist(c, g_))
            L.add('big-electric-pole', *q, 0, 2, 2); cur = q; k += 1; n += 1
        L.add('big-electric-pole', *g_, 0, 2, 2); n += 1
    L.paste(g); run2(g, 1.5); autowire(g); return f"{len(t['R'])} dead ports, {n} big poles"
