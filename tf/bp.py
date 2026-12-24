"""Builds with ghosts: a Plan collects entities by their top-left tile, and place() pastes them as one blueprint."""
import base64, zlib, json, math, os
from rc import *
SZ_FILE = os.path.join(HERE, "sizes.json")
def _sizes():
    if not os.path.exists(SZ_FILE):
        r = jl("R={} for n,p in pairs(prototypes.entity) do if p.items_to_place_this and #p.items_to_place_this>0 then R[n]={p.tile_width,p.tile_height,p.type} end end")
        json.dump(r, open(SZ_FILE, "w"))
    return json.load(open(SZ_FILE))
SZ = _sizes()
RT = json.load(open(os.path.join(HERE, "railtable.json")))
N, E, S, W = 0, 4, 8, 12
REACH = {"small-electric-pole": 7.5, "medium-electric-pole": 9, "big-electric-pole": 32}
class Plan:
    def __init__(s, name="plan"):
        s.name, s.ents, s.cells, s.sched, s.clash = name, [], {}, [], []
        s.wires = []
    def raw(s, name, cx, cy, d=0, **k):
        n = len(s.ents) + 1
        e = {"entity_number": n, "name": name, "position": {"x": cx, "y": cy}}
        if d: e["direction"] = d
        e.update(k); s.ents.append(e); return n
    def add(s, name, tx, ty, d=0, **k):
        """top-left tile tx,ty; w/h swap for a turned non-square piece"""
        w, h = SZ[name][:2]
        if d in (4, 12): w, h = h, w
        for i in range(w):
            for j in range(h):
                c = (tx+i, ty+j)
                if c in s.cells: s.clash.append((c, name, s.cells[c]))
                s.cells[c] = name
        return s.raw(name, tx + w/2, ty + h/2, d, **k)
    # ---- belts and hands
    def belt(s, pts, kind="transport-belt"):
        """a line of belts through corner tiles; the last tile keeps the last heading"""
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
            assert dx == 0 or dy == 0
            d = {(1, 0): E, (-1, 0): W, (0, 1): S, (0, -1): N}[dx, dy]
            x, y = x0, y0
            while (x, y) != (x1, y1): s.add(kind, x, y, d); x += dx; y += dy
        s.add(kind, *pts[-1], d)
    def ins(s, x, y, to, kind="inserter", **k):
        """an inserter that drops toward `to` (N E S W)"""
        return s.add(kind, x, y, (to + 8) % 16, **k)
    def asm(s, tx, ty, recipe, kind="assembling-machine-1", **k): return s.add(kind, tx, ty, 0, recipe=recipe, **k)
    def chest(s, x, y, kind="wooden-chest", req=None, bar=None, **k):
        if req: k["request_filters"] = {"sections": [{"index": 1, "filters": [{"index": i+1, "name": n, "quality": "normal", "comparator": "=", "count": c} for i, (n, c) in enumerate(req.items())]}]}
        if bar is not None: k["bar"] = bar
        return s.add(kind, x, y, 0, **k)
    def ug(s, x0, y0, x1, y1, kind="underground-belt"):
        d = E if x1 > x0 else W if x1 < x0 else S if y1 > y0 else N
        s.add(kind, x0, y0, d, type="input"); s.add(kind, x1, y1, d, type="output")
    def limit(s, item, n):
        """keywords for a hand that works only while the network holds fewer than n of item"""
        return dict(control_behavior={"connect_to_logistic_network": True, "logistic_condition": {"first_signal": {"name": item}, "constant": n, "comparator": "<"}})
    # ---- rails
    def track(s, x, y, d, moves):
        """turtle: S straight, L/R a 22.5 degree step (what the game lays), H half diagonal. Returns ends [(x,y,d)], one a move"""
        ends = [(x, y, d)]
        import re
        seq = "".join(c * int(n or 1) for c, n in re.findall(r"([SLRH])(\d*)", moves))
        for c in seq:
            o = RT["d%d" % d]["m"]
            want = {"S": 0, "H": 0, "L": -1, "R": 1}[c]
            m = [q for q in o if ((q["gd"] - d + 8) % 16) - 8 == want][0]
            key = (m["n"], x+m["dx"], y+m["dy"], m["d"])
            if key not in s.cells:
                s.cells[key] = 1; s.raw(m["n"], x+m["dx"], y+m["dy"], m["d"])
            x, y, d = x+m["gx"], y+m["gy"], m["gd"]
            ends.append((x, y, d))
        return ends
    def signal(s, end, chain=False, side="sig_out"):
        x, y, d = end
        o = RT["d%d" % d][side]
        s.raw("rail-chain-signal" if chain else "rail-signal", x+o[0], y+o[1], o[2])
    # ---- poles
    def wire_poles(s, reach_out=True):
        """joins the plan's poles to each other and to poles (or pole ghosts) that stand near, by shortest wires, as a tree plus near pairs"""
        P = [e for e in s.ents if e["name"] in REACH]
        if not P: return
        xs = [e["position"]["x"] for e in P]; ys = [e["position"]["y"] for e in P]
        old = []
        if reach_out:
            q = jl(f"R={{}} local a={{{{{min(xs)-32},{min(ys)-32}}},{{{max(xs)+32},{max(ys)+32}}}}} for _,e in pairs(S.find_entities_filtered{{area=a,type='electric-pole'}}) do R[#R+1]={{e.name,e.position.x,e.position.y,e.electric_network_id or 0}} end for _,e in pairs(S.find_entities_filtered{{area=a,name='entity-ghost',ghost_type='electric-pole'}}) do R[#R+1]={{e.ghost_name,e.position.x,e.position.y,-1}} end") or []
            have = {(e["name"], e["position"]["x"], e["position"]["y"]) for e in P}
            netid = {}
            for n, x, y, i in q:
                if (n, x, y) not in have: old.append((n, x, y)); netid[n, x, y] = i
        nodes = [(e["name"], e["position"]["x"], e["position"]["y"], e["entity_number"]) for e in P] + [(n, x, y, None) for n, x, y in old]
        pairs = []
        for i, a in enumerate(nodes):
            for j in range(i+1, len(nodes)):
                b = nodes[j]
                if a[3] is None and b[3] is None: continue
                r = min(REACH[a[0]], REACH[b[0]]); dd = math.hypot(a[1]-b[1], a[2]-b[2])
                if dd <= r: pairs.append((dd, i, j))
        pairs.sort()
        comp = list(range(len(nodes)))
        def find(i):
            while comp[i] != i: comp[i] = comp[comp[i]]; i = comp[i]
            return i
        # standing poles are grouped by the network they are in, so a new pole joins separate networks; ghosts count as one group
        first = {}
        for k in range(len(P), len(nodes)): comp[k] = first.setdefault(netid[nodes[k][:3]], k)
        def num(i):
            n = nodes[i]
            if n[3] is None:
                n = nodes[i] = (n[0], n[1], n[2], s.raw(n[0], n[1], n[2]))
            return n[3]
        for dd, i, j in pairs:
            if find(i) != find(j):
                comp[find(i)] = find(j); s.wires.append([num(i), 5, num(j), 5])
        roots = {find(i) for i in range(len(P))}
        if len(roots) > 1: print(f"  ! {s.name}: poles in {len(roots)} nets")
    def bill(s):
        b = {}
        for e in s.ents:
            n = {"straight-rail": ("rail", 1), "half-diagonal-rail": ("rail", 2), "curved-rail-a": ("rail", 3), "curved-rail-b": ("rail", 3)}.get(e["name"], (e["name"], 1))
            b[n[0]] = b.get(n[0], 0) + n[1]
        return b
    def string(s):
        # bias keeps absolute tiles: a 2 by 2 absolute grid, pasted on its cell 0,0
        d = {"blueprint": {"item": "blueprint", "label": s.name, "entities": s.ents, "wires": s.wires, "schedules": s.sched,
             "snap-to-grid": {"x": 2, "y": 2}, "absolute-snapping": True, "version": 562949958402048}}
        return "0" + base64.b64encode(zlib.compress(json.dumps(d).encode(), 9)).decode()
    def place(s, poles=True, free=False, show=True):
        if s.clash: print(f"  ! {s.name}: {len(s.clash)} clashes", s.clash[:8])
        if poles: s.wire_poles()
        lua("storage.bp='' ")
        t = s.string()
        for i in range(0, len(t), 3000): lua(f"storage.bp=storage.bp..'{t[i:i+3000]}'")
        r = lua("""local inv=game.create_inventory(1) inv.insert('blueprint') local b=inv[1] local ok=b.import_stack(storage.bp)
          local a=b.build_blueprint{surface=S,force=F,position={0,0},build_mode=defines.build_mode.forced,skip_fog_of_war=false} P(ok,#a) """
          + ("""for i=1,3 do for _,g in pairs(a) do if g.valid and g.name=='entity-ghost' then for _,t in pairs(S.find_entities_filtered{area=g.bounding_box,type={'tree','simple-entity'}}) do t.destroy() end g.revive{raise_revive=false} end end end """ if free else "") + "inv.destroy()")
        miss = s.missing()
        if show: print(f"{s.name}: import {r}; {len(s.ents)} pieces; refused {len(miss)} {miss[:6]}")
        return s
    def missing(s):
        """pieces that are neither standing nor ghosts after the paste"""
        L = "{" + ",".join("{'%s',%g,%g}" % (e["name"], e["position"]["x"], e["position"]["y"]) for e in s.ents) + "}"
        return jl(f"R={{}} for _,q in pairs({L}) do local a={{{{q[2]-0.3,q[3]-0.3}},{{q[2]+0.3,q[3]+0.3}}}} local ok=false for _,e in pairs(S.find_entities_filtered{{area=a}}) do if e.name==q[1] or (e.name=='entity-ghost' and e.ghost_name==q[1]) then ok=true end end if not ok then R[#R+1]=q[1]..' '..q[2]..','..q[3] end end") or []
# ---------------- looks and waits
def stock(*names):
    r = jl("R={} local s={} for _,n in pairs(F.logistic_networks.nauvis or {}) do for _,c in pairs(n.get_contents()) do s[c.name]=(s[c.name] or 0)+c.count end end R=s")
    return {n: r.get(n, 0) for n in names} if names else r
def ghosts():
    return jl("R={} for _,e in pairs(S.find_entities_filtered{name='entity-ghost'}) do R[e.ghost_name]=(R[e.ghost_name] or 0)+1 end") or {}
def left(): return jl("R={#S.find_entities_filtered{name='entity-ghost'},S.count_entities_filtered{to_be_deconstructed=true}}")
def wait_built(maxmin=5, upto=0, step=600):
    """time moves until at most `upto` ghosts are left, or maxmin game minutes are over"""
    t = 0
    while t < maxmin*3600:
        g = left()
        if g[0] + g[1] <= upto: break
        run(step); t += step
    g = ghosts()
    if g:
        st = stock()
        print(f"  [{tick()/3600:.1f}m] ghosts left:", {k: (v, st.get({'straight-rail':'rail','curved-rail-a':'rail','curved-rail-b':'rail'}.get(k,k), 0)) for k, v in g.items()})
    else: print(f"  [{tick()/3600:.1f}m] all built")
    return not g
def wait(cond, maxmin=30, step=600, what=""):
    """time moves until cond() is true"""
    t = 0
    while t < maxmin*3600:
        if cond(): print(f"  [{tick()/3600:.1f}m] {what} ok"); return True
        run(step); t += step
    print(f"  [{tick()/3600:.1f}m] {what} NOT reached"); return False
def research(*ts):
    lua("for _,n in pairs{" + ",".join(f"'{t}'" for t in ts) + "} do F.add_research(n) end")
    return queue()
def queue(): return jl("R={} for _,t in pairs(F.research_queue) do R[#R+1]=t.name end R[#R+1]=math.floor(F.research_progress*100)..'%'")
def known(t): return lua(f"P(F.technologies['{t}'].researched)") == "true"
def decon(x0, y0, x1, y1, names=None):
    f = ",name={" + ",".join(f"'{n}'" for n in names) + "}" if names else ""
    return lua(f"local n=0 for _,e in pairs(S.find_entities_filtered{{area={{{{{x0},{y0}}},{{{x1},{y1}}}}}{f}}}) do if e.force==F and e.order_deconstruction(F) then n=n+1 end end P(n)")
def status(x0=-448, y0=-448, x1=704, y1=448, types=("assembling-machine", "furnace", "mining-drill", "lab")):
    T = ",".join(f"'{t}'" for t in types)
    return jl("local st={} for k,v in pairs(defines.entity_status) do st[v]=k end R={} " + f"for _,e in pairs(S.find_entities_filtered{{area={{{{{x0},{y0}}},{{{x1},{y1}}}}},type={{{T}}},force=F}}) do local rc=(e.type=='assembling-machine' and e.get_recipe()) and e.get_recipe().name or e.type=='furnace' and e.previous_recipe and e.previous_recipe.name.name or '' local k=e.name..' '..tostring(rc)..' '..(st[e.status] or '?') R[k]=(R[k] or 0)+1 end")
# ---------------- a pod: one requester in the middle, a machine on each side, chests in the corners
SIDE = {"N": (0, -3), "E": (3, 0), "S": (0, 3), "W": (-3, 0)}
def pod(p, cx, cy, mach, req, links=(), kind="assembling-machine-1", poles=((2, -2), (-2, 2)), hand="inserter", skip_req=False):
    """mach {side: recipe}, req {item: n}. links: (dx, dy, to, chest or None, kw) puts a hand at dx,dy dropping `to`; the
    chest named stands where the hand drops (or takes, with '<' before its name)."""
    if not skip_req: p.chest(cx, cy, "requester-chest", req=req)
    step = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}; D = {"N": N, "E": E, "S": S, "W": W}
    for s, r in mach.items():
        dx, dy = SIDE[s]
        if r == "lab": p.add("lab", cx+dx-1, cy+dy-1)
        else: p.asm(cx+dx-1, cy+dy-1, r, kind=kind)
        p.ins(cx+step[s][0], cy+step[s][1], D[s], kind=hand)
    for l in links:
        dx, dy, to, ch = l[:4]; kw = l[4] if len(l) > 4 else {}
        p.ins(cx+dx, cy+dy, D[to], **kw)
        if ch:
            k = -1 if ch[0] == "<" else 1
            pos = (cx+dx+k*step[to][0], cy+dy+k*step[to][1])
            if pos not in p.cells: p.chest(*pos, kind=ch.lstrip("<"))
    for dx, dy in poles: p.add("medium-electric-pole", cx+dx, cy+dy)
def request(x, y, req):
    """sets what the requester chest on tile x,y asks for (replaces the old list)"""
    t = "{" + ",".join(f"['{k}']={v}" for k, v in req.items()) + "}"
    return lua(f"""local e=S.find_entities_filtered{{position={{{x+.5},{y+.5}}},type='logistic-container'}}[1] if not e then P('no chest') return end
      local pt=e.get_requester_point() local s=pt.get_section(1) or pt.add_section() for i=s.filters_count,1,-1 do s.clear_slot(i) end local i=0
      for n,c in pairs({t}) do i=i+1 s.set_slot(i,{{value={{type='item',name=n,quality='normal',comparator='='}},min=c}}) end P('ok '..i)""")
def recipe(x, y, r):
    """sets the recipe of the machine whose middle tile is x,y; what it held goes to the nearest storage chest, as a player's hands would do"""
    return lua(f"""local e=S.find_entities_filtered{{position={{{x+.5},{y+.5}}},type='assembling-machine'}}[1] if not e then
      local g=S.find_entities_filtered{{position={{{x+.5},{y+.5}}},name='entity-ghost'}}[1] if g then g.set_recipe('{r}') P('ghost set') else P('no machine') end return end
      local back=e.set_recipe('{r}') local c=S.find_entities_filtered{{name='storage-chest',force=F,limit=1}}[1] for _,b in pairs(back) do c.insert{{name=b.name,count=b.count}} end P('ok')""")
def made(item): return int(float(lua(f"P(F.get_item_production_statistics(S).get_input_count('{item}'))")))

def hand_limit(x, y, item, n):
    """the hand on tile x,y works only while the network holds fewer than n of item (its own window's logistic condition)"""
    return lua(f"""local e=S.find_entities_filtered{{position={{{x+.5},{y+.5}}},type='inserter'}}[1] if not e then P('no hand') return end
      local b=e.get_or_create_control_behavior() b.connect_to_logistic_network=true b.logistic_condition={{first_signal={{type='item',name='{item}'}},constant={n},comparator='<'}} P('ok')""")
RQ = """automation-2 fluid-handling oil-gathering advanced-material-processing fluid-wagon military stone-wall gun-turret fast-inserter oil-processing plastics sulfur-processing
advanced-circuit chemical-science-pack military-2 research-speed-1 research-speed-2 modules landfill concrete solar-energy bulk-inserter flammables battery steel-axe logistics-2 productivity-module electric-energy-accumulators speed-module
advanced-oil-processing lubricant electric-engine robotics low-density-structure rocket-fuel processing-unit construction-robotics logistic-robotics advanced-material-processing-2
rocket-silo production-science-pack utility-science-pack logistic-system worker-robots-speed-1 worker-robots-speed-2 inserter-capacity-bonus-1 inserter-capacity-bonus-2 mining-productivity-1 mining-productivity-2
exoskeleton-equipment inserter-capacity-bonus-3 laser military-3 stronger-explosives-2 research-speed-3 uranium-mining laser-turret physical-projectile-damage-4 weapon-shooting-speed-4 braking-force-1 electric-energy-distribution-2 nuclear-power research-speed-4 stronger-explosives-3 braking-force-2 worker-robots-storage-2""".split()
def rq(lst=RQ):
    """fills the research queue from the list, in order"""
    lua("for _,n in pairs{" + ",".join(f"'{t}'" for t in lst) + "} do local t=F.technologies[n] if t and not t.researched and #F.research_queue<7 then F.add_research(n) end end")
    return queue()
def standing(p, ignore=()):
    """our own things that stand where a plan wants to put another kind"""
    L = []
    for e in p.ents:
        w, h = SZ.get(e["name"], (3, 3))[:2]
        if e.get("direction", 0) in (4, 12): w, h = h, w
        if "rail" in e["name"] and "signal" not in e["name"]: w = h = 2
        L.append("{'%s',%g,%g,%g,%g}" % (e["name"], e["position"]["x"], e["position"]["y"], w/2-.1, h/2-.1))
    r = []
    for i in range(0, len(L), 400):
        r += jl("R={} for _,q in pairs({" + ",".join(L[i:i+400]) + "}) do for _,e in pairs(S.find_entities_filtered{area={{q[2]-q[4],q[3]-q[5]},{q[2]+q[4],q[3]+q[5]}},force=F}) do local n=e.name=='entity-ghost' and e.ghost_name or e.name if not (n==q[1] and math.abs(e.position.x-q[2])<.1 and math.abs(e.position.y-q[3])<.1) and e.type~='spider-vehicle' and e.type~='construction-robot' and e.type~='logistic-robot' and not n:find('spidertron') then R[#R+1]=q[1]..' '..q[2]..','..q[3]..' on '..n end end end") or []
    # curves lie over each other at a switch: that is meant
    r = [x for x in r if not ("rail" in x.split(" on ")[0] and "rail" in x.split(" on ")[1])]
    if r: print(f"  ! {p.name}: {len(r)} stand in the way:", r[:8])
    return r

_run0 = run
def run(ticks):
    """time moves on; the research list is kept in the queue, as a player who looks in would do"""
    r = _run0(ticks)
    if tick() - run.last > 3600: run.last = tick(); rq()
    return r
run.last = 0
def mins(m): return run(m*3600)
def take_plan(p, keep=()):
    """orders out exactly what a plan laid (same piece, place and heading), ghosts at once"""
    L = "{" + ",".join("{'%s',%g,%g,%d}" % (e["name"], e["position"]["x"], e["position"]["y"], e.get("direction", 0)) for e in p.ents if e["name"] not in keep) + "}"
    return lua(f"local k=0 for _,q in pairs({L}) do for _,e in pairs(S.find_entities_filtered{{area={{{{q[2]-.4,q[3]-.4}},{{q[2]+.4,q[3]+.4}}}},force=F}}) do if e.name=='entity-ghost' and e.ghost_name==q[1] then e.destroy() k=k+1 elseif e.name==q[1] and e.direction==q[4] and e.order_deconstruction(F) then k=k+1 end end end P(k)")
def upgrade(pts, to="fast-inserter"):
    """orders the hands on these tiles up to a better kind (the upgrade planner's order)"""
    L = "{" + ",".join(f"{{{x}+.5,{y}+.5}}" for x, y in pts) + "}"
    return lua(f"local n=0 for _,q in pairs({L}) do for _,e in pairs(S.find_entities_filtered{{position=q,type='inserter',force=F}}) do if e.name~='{to}' and e.order_upgrade{{target='{to}',force=F}} then n=n+1 end end end P('up',n)")
