"""Where everything stands, and the hand moves used before combinators are known.
Cells are tiles (x east, y south). direction of an inserter = the side it picks from (12 = west)."""
from fac import *
ROW = dict(am1=5, am2=10, am3=15, stone=20, steel=25)      # centre rows of the west column of machines
REQ_X, INS_X, OUT_X, PRV_X = -13, -12, -8, -7
def req(items=None, circuit=False):
    kw = dict(request_filters=dict(trash_not_requested=True, sections=[dict(index=1, filters=[dict(index=i+1, name=n, quality="normal", comparator="=", count=c) for i, (n, c) in enumerate((items or {}).items())])]))
    if circuit: kw["control_behavior"] = dict(circuit_mode_of_operation=1)
    return kw
def E(b, name, x, y, d=0, w=1, h=1, **kw):
    """x,y = the top-left tile of the footprint"""
    return b.add(name, x+w/2, y+h/2, d, **kw)
def belt(b, pts, name="transport-belt"):
    """belts along corner points, the last tile keeps the last heading"""
    n = 0
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = (x1 > x0)-(x1 < x0), (y1 > y0)-(y1 < y0); d = {(0,-1):0,(1,0):4,(0,1):8,(-1,0):12}[(dx, dy)]
        while (x0, y0) != (x1, y1): E(b, name, x0, y0, d); x0 += dx; y0 += dy; n += 1
    E(b, name, x0, y0, d); return n+1
def pipes(b, pts):
    seen = set()
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        dx, dy = (x1 > x0)-(x1 < x0), (y1 > y0)-(y1 < y0)
        while True:
            if (x0, y0) not in seen: E(b, "pipe", x0, y0); seen.add((x0, y0))
            if (x0, y0) == (x1, y1): break
            x0 += dx; y0 += dy
def poles(b, pts, name="medium-electric-pole", links=()):
    ids = {p: E(b, name, *p) for p in pts}
    for a, c in links: b.wire(ids[a], 5, ids[c], 5)
    return ids

class Hand:
    """one player's clicks from the map view: a recipe, a request, a wait"""
    def __init__(s, g): s.g = g; s.rec = {}
    def stock(s, *names):
        r = s.g.lua("local n=S.find_logistic_network_by_position({8,8},F) local o={} for _,c in pairs(n.get_contents()) do if c.quality=='normal' then o[c.name]=(o[c.name] or 0)+c.count end end rcon.print(helpers.table_to_json(o))", js=True)
        r = r if isinstance(r, dict) else {}
        return r if not names else [r.get(n, 0) for n in names]
    def request(s, x, y, items):
        t = " ".join(f"p.set_slot({i+1},{{value={{type='item',name='{n}',quality='normal'}},min={c}}})" for i, (n, c) in enumerate(items.items()))
        s.g.lua(f"local e=S.find_entity('requester-chest',{{{x+.5},{y+.5}}}) local p=e.get_logistic_point(defines.logistic_member_index.logistic_container).get_section(1) for i=1,p.filters_count do p.clear_slot(i) end {t}")
    def recipe(s, x, y, kind, name):
        """items the change gives back go into the cell's out chest, as they go to a player's hands"""
        s.g.lua(f"local e=S.find_entity('{kind}',{{{x+.5},{y+.5}}}) local back=e.set_recipe('{name}') local c=S.find_entity('passive-provider-chest',{{{PRV_X+.5},{y+.5}}}) for _,i in pairs(back) do c.insert(i) end")
    def ingredients(s, item):
        if item not in s.rec:
            s.rec[item] = s.g.lua(f"local r=prototypes.recipe['{item}'] local i={{}} for _,k in pairs(r.ingredients) do i[k.name]=k.amount end rcon.print(helpers.table_to_json{{ing=i,n=r.products[1].amount,t=r.energy}})", js=True)
        return s.rec[item]
    def made(s, item): return int(float(s.g.lua(f"rcon.print(F.get_item_production_statistics(S).get_input_count('{item}'))")))
    def craft(s, item, n, stop="false", depth=0, kind="assembling-machine-1", y=ROW["am1"], x=-10):
        """have n of item: from stock what is there, the rest made on one machine, its parts first.
        Counts what is made, not what lies in stock. `stop` ends the wait early (a study done)."""
        r = s.ingredients(item)
        if depth: n -= s.stock(item)[0]
        if n <= 0: return True
        runs = -(-n//r["n"])
        for _ in range(3):                      # a part may eat another part's stock (circuits eat cable): look again until all lie there
            for i, c in r["ing"].items():
                if i not in RAW and not s.craft(i, c*runs, stop, depth+1, kind, y, x): return False
        s.smelt({i: c*runs for i, c in r["ing"].items()})
        for i, c in r["ing"].items():
            if i in RAW and not s.g.until(f"({stop}) or S.find_logistic_network_by_position({{8,8}},F).get_item_count('{i}')>={min(c*runs, 60)}", 7200, 20, f"{i} for {item}"): return False
        goal = s.made(item)+n
        s.recipe(x, y, kind, item); s.request(REQ_X, y, {i: min(c*runs, 200) for i, c in r["ing"].items()})
        ok = s.g.until(f"({stop}) or F.get_item_production_statistics(S).get_input_count('{item}')>={goal}", 240+runs*r["t"]*2*4, 5, f"{n} {item}")
        s.request(REQ_X, y, {}); s.g.run(3)
        print(f"{'  '*depth}{s.g.clock()} {item} +{n}", flush=True); return ok
    def smelt(s, need):
        """the one furnace goes to the plate that is shortest, counting what is asked now"""
        st = s.stock(); left = {p: st.get(p, 0)-need.get(p, 0) for p in ("iron-plate", "copper-plate")}
        p = min(left, key=left.get)
        if st.get(p.replace("plate", "ore"), 0) < 5: p = "iron-plate"
        if getattr(s, "ore", None) != p: s.ore = p; s.request(REQ_X, ROW["stone"], {p.replace("plate", "ore"): 50, "coal": 5})
    def research(s, *techs):
        """these first; the driver keeps the queue filled from here on (Game.study)"""
        s.g.lua("while #F.research_queue>0 do F.cancel_current_research() end"); s.g.first = list(techs); s.g.studies = True; s.g.study()
    def known(s, t, limit=7200): return s.g.until(f"F.technologies['{t}'].researched", limit, 20, t)
    def status(s):
        return s.g.lua("""local st={} for k,v in pairs(defines.entity_status) do st[v]=k end
for _,e in pairs(S.find_entities_filtered{force=F}) do if e.name=='entity-ghost' then rcon.print('GHOST '..e.ghost_name..' '..e.position.x..','..e.position.y) elseif e.status and e.status~=1 and e.type~='solar-panel' and not (e.type=='inserter' and e.status~=defines.entity_status.no_power) and st[e.status]~='normal' then rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..st[e.status]) end end""")
RAW = {"iron-plate", "copper-plate", "steel-plate", "stone", "coal", "iron-ore", "copper-ore", "stone-brick", "plastic-bar", "sulfur"}
def packs(h, tech, items=("automation-science-pack",), lot=10):
    """lots of packs until the study is done"""
    done = f"F.technologies['{tech}'].researched"
    while h.g.lua(f"rcon.print(tostring({done}))") != "true":
        for i in items:
            if h.stock(i)[0] < lot: h.craft(i, lot, stop=done)
        h.g.run(10)
    print(h.g.clock(), "KNOWN", tech, flush=True)
def capped(item, n): return dict(control_behavior=dict(connect_to_logistic_network=True, logistic_condition=dict(first_signal=sig(item), comparator="<", constant=n)))
def spid(g, *w): return g.fk("game", "--sim", "--file", "fk/library/spider.lua", *w)
def aboard(items): return "(function() local s=S.find_entities_filtered{name='spidertron'}[1] return "+" and ".join(f"s.get_item_count('{n}')>={c}" for n, c in items.items())+" end)()"
def home(g): spid(g, "go", "14,4"); spid(g, "requests", "clear", "construction-robot=10:10")
def fetch(g, items, limit=300):
    """load the spider by its requests; its ten robots stay asked for, all else it carries home goes back by logistics (else its robots hover with full hands)"""
    spid(g, "requests", "clear", "construction-robot=10:10", *[f"{n}={c}:{c}" for n, c in items.items()]); ok = g.until(aboard(items), limit, 5, "aboard"); spid(g, "requests", "clear", "construction-robot=10:10", *[f"{n}={c}:{c}" for n, c in items.items()]); return ok
def upgrade(g, x, y, old, new): return g.lua(f"local e=S.find_entity('{old}',{{{x+.5},{y+.5}}}) rcon.print(tostring(e and e.order_upgrade{{target='{new}',force=F}}))")
def built(g, limit=900, what="all built"): ok = g.until("S.count_entities_filtered{name='entity-ghost'}==0 and #S.find_entities_filtered{to_be_upgraded=true,limit=1}==0", limit, 10, what); print(what, ok, g.clock(), flush=True); return ok
