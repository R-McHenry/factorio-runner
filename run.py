"""run: the hand that plays the fair run. Ghosts, orders to robots, recipes, research and waiting; it creates no items.

What it may do is what a player at the map screen may do: lay blueprints, order things taken away, ask robots to bring fuel or
goods to a machine, set recipes, requests and limits, queue research, send the spider, wait."""
import os, sys, json, time, functools
from gm import G, lay_lua, snapped
from railkit import Sheet, sig
from checks import _cat, clashes, tiles
from fk.api import read_layout
from fk.game import write as W
H = os.path.dirname(os.path.abspath(__file__))
SEC = 60; MIN = 3600

class Sheet2(Sheet):
    """A Sheet that also takes tiles: put a piece by the tile of its upper left corner."""
    def tile(s, name, tx, ty, d=0, **kw):
        w, h = _cat.size(name)
        if d in (4, 12): w, h = h, w
        return s.put(name, tx + w / 2, ty + h / 2, d, **kw)
    def belt(s, *pts, name="transport-belt"):
        """A belt through corner tiles; the last tile keeps the direction of its leg."""
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            dx = (x1 > x0) - (x1 < x0); dy = (y1 > y0) - (y1 < y0); d = {(0, -1): 0, (1, 0): 4, (0, 1): 8, (-1, 0): 12}[dx, dy]
            x, y = x0, y0
            while (x, y) != (x1, y1):
                s._one(name, x, y, d); x += dx; y += dy
        s._one(name, x1, y1, d)
    def _one(s, name, x, y, d):
        for q in (0, 4, 8, 12): s.e.pop((name, x + .5, y + .5, q), None)
        s.tile(name, x, y, d)
    def splitter(s, x, y, d, name="splitter"):
        """A splitter in place of whatever belts of this sheet lie under it."""
        for q in ([(x, y), (x + 1, y)] if d in (0, 8) else [(x, y), (x, y + 1)]):
            for w in (0, 4, 8, 12): s.e.pop(("transport-belt", q[0] + .5, q[1] + .5, w), None)
        return s.tile(name, x, y, d)
    def wire(s, a, b, c=5): s.wires.append((a, c, b, c))
    def chain(s, name, pts, link=None):
        """Poles at tiles, each wired to the one before."""
        k = [s.tile(name, *p) for p in pts]
        for a, b in zip(k, k[1:]): s.wire(a, b)
        return k

class Run(G):
    def __init__(s, folder=".game/main", log=True):
        super().__init__(folder); s.agenda = []; s.tended = 0; s.logf = open(os.path.join(H, "out", "log.txt"), "a") if log else None
    @property
    def tick(s): return s.g.tick()
    def clock(s): t = s.tick; return f"{t // 216000}:{t // 3600 % 60:02d}:{t // 60 % 60:02d}"
    def say(s, *a):
        m = s.clock() + "  " + " ".join(map(str, a)); print(m, flush=True)
        if s.logf: s.logf.write(m + "\n"); s.logf.flush()
    def go(s, ticks): s.g.run_to(s.tick + int(ticks)); return s
    def wait(s, cond, why="", every=20 * SEC, limit=60 * MIN):
        """Lets the game run until cond() is true. True, or False with a line when it took too long."""
        t0 = s.tick
        while not cond():
            if s.tick - t0 >= limit: s.say("GAVE UP waiting:", why); return False
            if s.agenda and s.tick - s.tended > MIN: s.tended = s.tick; s.study()
            s.go(every)
        s.say("ok:", why) if why else None; return True
    def js(s, code): return json.loads(s.lua("rcon.print(helpers.table_to_json((function() " + code + " end)()))"))
    # ---- what there is
    def stock(s, item=None):
        c = s.js("local o={} for _,n in pairs(game.forces.player.logistic_networks.nauvis or {}) do for _,i in pairs(n.get_contents()) do o[i.name]=(o[i.name] or 0)+i.count end end o._=0 return o")
        return c if item is None else c.get(item, 0)
    def made(s, item): return int(s.lua(f"rcon.print(game.forces.player.get_item_production_statistics('nauvis').get_input_count('{item}'))"))
    def in_labs(s, item):
        """What the labs' own chest holds: it is asked for, so no store lists it."""
        return int(s.lua(f"local n=0 for _,c in pairs(game.surfaces.nauvis.find_entities_filtered{{name='requester-chest',position={{181.5,-49.5}},radius=0.6}}) do n=n+c.get_item_count('{item}') end rcon.print(n)"))
    def ghosts(s): return s.js("local o={_=0} for _,g in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost'}) do o[g.ghost_name]=(o[g.ghost_name] or 0)+1 o._=o._+1 end return o")
    def known(s, tech): return s.lua(f"rcon.print(tostring(game.forces.player.technologies['{tech}'].researched))") == "true"
    # ---- what a player does
    def paste(s, fkp, name=""):
        r = W.paste(s.g, read_layout(os.path.join(H, fkp)), ghosts=True, name=name or os.path.basename(fkp))
        bad = [f.msg for f in r.findings if not f.warning]
        s.say("paste", fkp, *(bad[:3])); return r
    def lay(s, sheet, what="", check=True):
        c = clashes(sheet) if check else []
        if c: s.say("CLASH in", what, c[:4])
        for a, _, b, _ in sheet.wires:                          # a wire longer than the poles' reach is dropped by the game without a word
            R = {"big-electric-pole": 30, "medium-electric-pole": 9}
            if a[0] in R and b[0] in R and ((a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2) ** .5 > min(R[a[0]], R[b[0]]): s.say("WIRE too long in", what, a, b)
        r = super().lay(sheet); s.say("lay", what, r); no = s.refused(sheet)
        if no: s.say("  REFUSED by the ground:", len(no), no[:8])
        return r
    def refused(s, sheet):
        """What of a drawing stands neither built nor as a ghost: cliffs, water, unseen ground, or something else in its place."""
        have = {(a, b, c) for a, b, c in s.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player'}) do o[#o+1]={e.type=='entity-ghost' and e.ghost_name or e.name,e.position.x,e.position.y} end return o")}
        return sorted(k for k in sheet.e if k[:3] not in have and k[0] not in ("locomotive", "cargo-wagon"))
    def splice(s, *spl, name="splitter"):
        """Splitters into running belts, each (x, y, d) by its upper left tile: robots lift the belt first, or the game refuses the ghost."""
        S = Sheet2(); n = 0
        for x, y, d in spl:
            k = S.tile(name, x, y, d); c = tiles(*k); n += int(s.decon(min(a for a, _ in c), min(b for _, b in c), max(a for a, _ in c), max(b for _, b in c), ["transport-belt", "fast-transport-belt"]))
        s.go(8 * SEC); s.wait(lambda: s.lua("local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='transport-belt',to_be_deconstructed=true}) do n=n+1 end rcon.print(n)") == "0", "", every=3 * SEC, limit=12 * MIN)
        s.lay(S, f"{len(spl)} splitters")
    def built(s, what="", limit=30 * MIN, leave=0, area=None):
        a = f",area={{{{{area[0]},{area[1]}}},{{{area[2]},{area[3]}}}}}" if area else ""
        n = lambda: int(s.lua(f"rcon.print(game.surfaces.nauvis.count_entities_filtered{{name='entity-ghost'{a}}})"))
        ok = s.wait(lambda: n() <= leave, "built " + what, every=5 * SEC, limit=limit)
        if not ok: s.say("  still ghosts:", s.ghosts())
        return ok
    def research(s, *t): s.say("research", s.lua(f"local f=game.forces.player local n=0 for _,t in pairs({{{','.join(repr(x) for x in t)}}}) do if not f.technologies[t].researched and f.add_research(t) then n=n+1 end end rcon.print(n..' queued, now '..#f.research_queue)"))
    def study(s):
        """Keeps the game's research queue (seven places) filled from the agenda, in order."""
        s.agenda = s.js(f"local f=game.forces.player local left={{}} for _,t in ipairs({{{','.join(repr(x) for x in s.agenda)}}}) do local k=f.technologies[t] if not k.researched then left[#left+1]=t if #f.research_queue<7 then f.add_research(t) end end end left[#left+1]='' return left")[:-1]
    def carry(s, x, y, item, n, name=None):
        """Robots bring n of an item to the entity standing on tile x, y."""
        r = W.carry(s.g, (x, y), item, n, "in", name=name)
        for f in r.findings:
            if not f.warning: s.say("carry", item, x, y, f.msg)
    def decon(s, x0, y0, x1, y1, names=None):
        f = f",name={{{','.join(repr(n) for n in names)}}}" if names else ",force='player'"
        return s.lua(f"local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{area={{{{{x0},{y0}}},{{{x1 + 1},{y1 + 1}}}}}{f}}}) do if e.type~='character' and e.type~='spider-vehicle' and e.type~='spider-leg' and e.type~='construction-robot' and e.type~='logistic-robot' and e.type~='resource' then if e.name=='entity-ghost' then e.destroy() elseif e.order_deconstruction('player') then n=n+1 end end end rcon.print(n)")
    def load(s, name):
        if name != "live": s.g.load(name)          # live: the game goes on as it stands
        s.tended = 0
    def save(s, name): s.g.save(name); s.say("saved", name)
    def recipe(s, item):
        return _recipes()[item]

@functools.lru_cache(None)
def _recipes():
    """Item -> (seconds, made, {ingredient: n}) of the plain recipes, read once from a game."""
    return json.load(open(os.path.join(H, "recipes.json")))

# ---- benches: an assembler between a requester and a provider chest; the plan sets its recipe
class Benches:
    """Bench i stands at a 7 by 3 plot. Its out-hand works only while the network holds less than the target."""
    def __init__(s, r, plots): s.r, s.plots = r, plots; s.job = {}; s.quiet = False
    def sheet(s, i, machine="assembling-machine-1"):
        x, y = s.plots[i]; S = Sheet2()
        S.tile("requester-chest", x, y + 1); S.tile("inserter", x + 1, y + 1, 12); S.tile(machine, x + 2, y)
        S.tile("inserter", x + 5, y + 1, 12); S.tile("passive-provider-chest", x + 6, y + 1)
        return S
    def set(s, i, item, target, secs=60, cap=100000):
        """Bench i makes item until the network holds target. The chest asks for what secs of work take."""
        r = s.r; t, out, ing = r.recipe(item); x, y = s.plots[i]
        speed = {"assembling-machine-1": .5, "assembling-machine-2": .75, "assembling-machine-3": 1.25}
        code = f"""local S=game.surfaces.nauvis local function at(n,x,y) return S.find_entities_filtered{{type=n,area={{{{x,y}},{{x+1,y+1}}}}}}[1] end
local m=at('assembling-machine',{x + 3},{y + 1}) local q=at('logistic-container',{x},{y + 1}) local h=at('inserter',{x + 1},{y + 1}) local o=at('inserter',{x + 5},{y + 1}) local pv=at('logistic-container',{x + 6},{y + 1})
if not (m and q and h and o and pv) then rcon.print('bench {i} is not whole') return end
local old=m.get_recipe() and m.get_recipe().name
if old~='{item}' then
 for _,i in pairs(m.set_recipe('{item}') or {{}}) do pv.insert(i) end
 local bad=h.held_stack.valid_for_read and not ({{{','.join(f"['{a}']=1" for a in ing)}}})[h.held_stack.name]
 if bad then h.order_deconstruction('player') S.create_entity{{name='entity-ghost',inner_name='fast-inserter',position=h.position,direction=12,force='player'}} end
end
local sp=m.crafting_speed local p=q.get_requester_point() p.trash_not_requested=true
while p.sections_count>0 do p.remove_section(1) end local sec=p.add_section()
local n=math.min({cap},math.max(1,math.ceil({secs}*sp/{t})))
{''.join(f"sec.set_slot({k + 1},{{value={{type='item',name='{a}',quality='normal',comparator='='}},min=math.max({b},math.min({b}*n,200))}}) " for k, (a, b) in enumerate(ing.items()))}
local c=o.get_or_create_control_behavior() c.connect_to_logistic_network=true c.logistic_condition={{first_signal={{type='item',name='{item}'}},comparator='<',constant={target}}}
rcon.print('bench {i}: '..(old or 'nothing')..' -> {item}, up to {target}')"""
        a = r.lua(code)
        if 'not whole' in a: s.job.pop(i, None)                 # its new hand is still on the way: the next look tries again
        else: s.job[i] = (item, target); r.say(a)

class Quads(Benches):
    """Four machines round one requester (parts.quad), by its chest's tile. All four make one thing."""
    def set(s, i, item, target, secs=60, cap=100000):
        r = s.r; t, out, ing = r.recipe(item); x, y = s.plots[i]
        code = f"""local S=game.surfaces.nauvis local A={{{{{x - 4},{y - 4}}},{{{x + 5},{y + 5}}}}} local ms=S.find_entities_filtered{{type='assembling-machine',area=A}}
local q=S.find_entities_filtered{{name='requester-chest',position={{{x}.5+0,{y}.5}},radius=0.4}}[1] or S.find_entities_filtered{{name='requester-chest',area=A}}[1] if not q or #ms==0 then rcon.print('quad {i} is not there') return end
local box=S.find_entities_filtered{{type='logistic-container',name={{'storage-chest','passive-provider-chest'}},area=A}}[1] local sw=false
for _,m in pairs(ms) do local old=m.get_recipe() if not old or old.name~='{item}' then for _,k in pairs(m.set_recipe('{item}') or {{}}) do box.insert(k) end sw=sw or old~=nil end end
for _,h in pairs(S.find_entities_filtered{{type='inserter',area=A}}) do if (h.pickup_target==q) then
 if sw and h.held_stack.valid_for_read then local p,d=h.position,h.direction h.order_deconstruction('player') S.create_entity{{name='entity-ghost',inner_name='fast-inserter',position=p,direction=d,force='player'}} end
else local c=h.get_or_create_control_behavior() c.connect_to_logistic_network=true c.logistic_condition={{first_signal={{type='item',name='{item}'}},comparator='<',constant={target}}} end end
local p=q.get_requester_point() p.trash_not_requested=true while p.sections_count>0 do p.remove_section(1) end local sec=p.add_section()
local n=math.min({cap},math.max(1,math.ceil({secs}*#ms*ms[1].crafting_speed/{t})))
{''.join(f"sec.set_slot({k + 1},{{value={{type='item',name='{a}',quality='normal',comparator='='}},min=math.max({b},math.min({b}*n,200))}}) " for k, (a, b) in enumerate(ing.items()))}
rcon.print('quad {i}: '..#ms..' machines -> {item}, up to {target}')"""
        s.job[i] = (item, target); r.say(r.lua(code))

class Yard:
    """Benches and quads as one: the quads stand behind the benches, numbered from 100."""
    def __init__(s, B, Q): s.B, s.Q = B, Q; s.plots = B.plots; s.job = {}; s.quiet = True
    def set(s, i, item, target, **kw):
        if i >= 100: s.Q.set(i - 100, item, target, **kw); s.job[i] = (item, target)
        else:
            s.B.set(i, item, target, **kw)
            if i in s.B.job: s.job[i] = s.B.job[i]
            else: s.job.pop(i, None)
class Workshop:
    """The benches as one workshop. What to make is read off the map: what the ghosts lack, plus a shelf stock (`want`), worked back to
    parts. Each look gives every bench the most work left among the things whose parts are in stock: a player at the map does the same."""
    RAW = {"iron-plate", "copper-plate", "steel-plate", "stone", "coal", "stone-brick", "plastic-bar", "sulfur", "battery", "wood", "uranium-fuel-cell", "iron-ore", "copper-ore"}
    def __init__(s, r, B, want=None): s.r, s.B = r, B; s.want = dict(want or {}); s.benches = [i for i in range(len(B.plots)) if i not in (4, 7, 8, 9)]; B.quiet = True
    def lacks(s):
        d = s.r.js("""local g={_=0} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{type='entity-ghost'}) do local p=e.position local i=e.ghost_prototype.items_to_place_this[1] if (p.x<FARX and p.y>-125 and p.y<125) then g[i.name]=(g[i.name] or 0)+i.count g._=g._+1 end end
for _,p in pairs(game.surfaces.nauvis.find_entities_filtered{type='item-request-proxy'}) do for _,q in pairs(p.item_requests) do g[q.name]=(g[q.name] or 0)+q.count end end
local s={_=0} for _,n in pairs(game.forces.player.logistic_networks.nauvis or {}) do for _,i in pairs(n.get_contents()) do s[i.name]=(s[i.name] or 0)+i.count end end
local on={_=0} for n,x in pairs(game.forces.player.recipes) do if x.enabled then on[n]=1 end end return {g=g,s=s,on=on}""".replace("FARX", str(getattr(s, "farx", 1e9))).replace("p.y>-125 and p.y<125", "p.y>-125 and p.y<125" if hasattr(s, "farx") else "true"))
        return d["g"], d["s"], d["on"]
    def needs(s):
        g, st, on = s.lacks(); s.st = st; s.on = on; left = dict(st); need = {}
        def ask(item, n, depth=0):
            if n <= 0 or depth > 8: return
            have = max(0, left.get(item, 0)); use = min(have, n); left[item] = left.get(item, 0) - use; n -= use
            if n <= 0 or item in s.RAW or item not in _recipes(): return
            need[item] = need.get(item, 0) + n; t, out, ing = s.r.recipe(item)
            for a, b in ing.items(): ask(a, b * n / out, depth + 1)
        s.prio = set()
        for i, n in getattr(s, "first", {}).items(): ask(i, n)
        s.prio = set(need)                                            # `first`: these and their parts go before everything else, whatever work is left elsewhere
        for i, n in ([(i, n) for i, n in g.items() if i not in getattr(s, 'later', ())] if not getattr(s, "only", False) else []) + list(s.want.items()):          # only: what is wanted, ghosts wait
            if i != "_": ask(i, n)
        s.g = g; return need
    def step(s, benches=None):
        need = s.needs(); benches = list(benches if benches is not None else s.benches); R = s.r
        work = {i: n * R.recipe(i)[0] / R.recipe(i)[1] for i, n in need.items() if i in s.on}
        def ready(i): k = min(2, -(-need[i] // R.recipe(i)[1])); return all(s.st.get(a, 0) >= min(b * k, 200) for a, b in R.recipe(i)[2].items())
        cand = {i: w for i, w in work.items() if ready(i)}
        crafts = lambda i: min([need[i] / R.recipe(i)[1]] + [s.st.get(a, 0) / b for a, b in R.recipe(i)[2].items()])
        since = s.__dict__.setdefault("since", {}); now = R.tick
        # patience: a bench keeps what it makes for four minutes while it is still wanted; robots need that long to bring the parts
        if s.prio & set(cand): since.update({b: -10**9 for b in benches[-2:] if s.B.job.get(b, (None,))[0] not in s.prio})
        keep = {b: s.B.job[b][0] for b in benches if s.B.job.get(b, (None,))[0] in need and now - since.get(b, -10**9) < 6 * MIN}
        for b, i in keep.items(): s.limit(b, i, need)
        free = [b for b in benches if b not in keep]
        if not cand or not free: return need
        # the most work left per bench first; an item gets no more benches than its parts in stock can feed
        give = {i: list(keep.values()).count(i) for i in cand}; most = {i: max(1, int(crafts(i) // (2 if R.recipe(i)[0] >= 5 else 10))) for i in cand}
        for b in sorted(free, key=lambda b: -(b >= 100)):
            open_ = [i for i in cand if give[i] < most[i]]
            if not open_: break
            i = max(open_, key=lambda i: cand[i] / (give[i] + 1) + (1e6 if give[i] == 0 else 0) + (1e7 if i in s.prio else 0)); give[i] += 1
            if s.B.job.get(b, (None,))[0] == i: s.limit(b, i, need)
            else: s.limit(b, i, need, True)
            since[b] = now
        return need
    def limit(s, b, item, need, new=False):
        t = int(max(1, s.st.get(item, 0)) + need[item] + 2)
        if new or s.B.job.get(b, (0, 0))[1] < s.st.get(item, 0) + min(need[item], 1): s.B.set(b, item, t, secs=40)
    def until(s, cond, why, every=40 * SEC, limit=120 * MIN, benches=None, hook=None):
        t0 = s.r.tick
        while not cond():
            if s.r.tick - t0 > limit: s.r.say("GAVE UP", why, "needs", {k: round(v) for k, v in s.needs().items()}, "ghosts", s.g); return False
            s.step(benches)
            if s.r.agenda: s.r.study()
            if hook: hook()
            s.r.go(every)
        s.r.say("ok:", why); return True
