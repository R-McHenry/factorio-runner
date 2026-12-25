"""The control block: which recipe a machine runs, decided by circuit from the network's stock.

A machine's block lies west of its row, five tiles high, one column a recipe, the highest priority next to the machine:
  stage 1  stock (red, from the roboport) under the target (green, from the target combinator) and parts in stock -> signal-P = 2^k
  stage 2  the held P has k as its highest bit -> the recipe's own signal x 1,000,000, and its parts x a batch
Between the two a latch passes P on once a clock turn, so a machine keeps a recipe for at least DWELL ticks.
Behind stage 2 two filters part the recipe (to the machine) from the parts (to its request chest)."""
from base import *
BIG = 1000000
# made one at a time: parts for a single run are enough to choose it, and no more are fetched
ONES = {"assembling-machine-1", "assembling-machine-2", "assembling-machine-3", "steel-furnace", "electric-furnace", "pump", "pumpjack", "oil-refinery", "chemical-plant", "storage-tank", "electric-mining-drill", "beacon", "rocket-silo", "cargo-landing-pad",
        "centrifuge", "asteroid-collector", "crusher", "thruster", "cargo-bay", "space-platform-starter-pack", "roboport", "gun-turret", "foundry", "electromagnetic-plant", "recycler", "big-mining-drill", "solar-panel"}
PHASES = 6
WORK = dict(read_working=True, working_signal=dict(type="virtual", name="signal-W"))
def phase(a, b, dwell=1200):
    """only in turns a..b-1 of every six: a recipe whose fluid may not come must not hold its machine for ever"""
    return [cond("signal-G", ">", a*dwell, G), cond("signal-G", "<=", b*dwell, G)]
class Brain:
    TRUNK = False      # step 34: both ores come up one belt past the furnaces
    def __init__(s, b): s.b, s.rows = b, {}
    def dec(s, x, y, conds, outs): return s.b.add("decider-combinator", x+.5, y+1, 0, control_behavior=decider(conds, outs))
    def ari(s, x, y, a, op, c, o): return s.b.add("arithmetic-combinator", x+.5, y+1, 0, control_behavior=dict(arithmetic_conditions=dict(first_signal=sig(a), operation=op, second_constant=c, output_signal=sig(o))))
    def row(s, c, recipes, speed, targets, smelt=False, dwell_s=20, ox=0, hold=False):
        """recipes: names, best first (or (name, floor, batch)); c the machine's centre row. Returns ids."""
        b, n, oc = s.b, len(recipes),  4 if smelt else 3; R1, R2, n_ = [], [], n
        for i, rec in enumerate(recipes):
            extra = rec[3] if isinstance(rec, tuple) and len(rec) > 3 else []        # further conditions of stage 1
            name, floor, batch = rec[:3] if isinstance(rec, tuple) else (rec, 1, 1) if rec in ONES else (rec, 2, None)
            r = RECIPES[name]; k = n-1-i; x = ox-17-i
            if batch is None: batch = max(2, min(40, int(dwell_s*1.0*speed/r["t"])+1))
            batch = min([batch]+[max(1, 200//q) for q in r["ing"].values()]) if name not in ONES else 1
            a = s.dec(x, c-2, [cond(r["out"], "<", r["out"], R, G)]+[cond(p, ">=", max(1, q*floor), R) for p, q in r["ing"].items()]+extra, [out("signal-P", 2**k)])
            top = [cond("signal-P", ">=", 2**k, G)]+([cond("signal-P", "<", 2**(k+1), G)] if k < 30 else [])
            z = s.dec(x, c+1, top, ([] if smelt else [out(dict(name=name, type="recipe"), BIG)])+[out(p, q*batch) for p, q in r["ing"].items()]+[out(p, int(q)) for p, q in r["fl"].items()])
            if R1: b.wire(R1[-1], 1, a, 1); b.wire(R1[-1], 2, a, 2); b.wire(R1[-1], 3, a, 3); b.wire(R2[-1], 2, z, 2); b.wire(R2[-1], oc, z, oc)
            R1.append(a); R2.append(z)
        la = s.dec(ox-15, c-2, [cond("signal-C", "=", 1, G)], [out("signal-P", nets=R)])      # green shows the clock a tick after red does,
        lb = s.dec(ox-16, c-2, [cond("signal-C", "!=", 2, R)], [out("signal-P", nets=G)])     # so 1 there and 2 here are the same tick: no gap
        b.wire(R1[0], 3, la, 1); b.wire(la, 4, lb, 4); b.wire(lb, 4, lb, 2); b.wire(lb, 4, R2[0], 2)
        end = min(ox-17-n+1, (ox-27 if n > 10 else ox-29) if any(RECIPES[x[0] if isinstance(x, tuple) else x]['fl'] for x in recipes) else 0); at = [ox-15]      # poles till the last column lies within three tiles of one
        while at[-1]-3 > end: at.append(max(at[-1]-7, end))
        ps = [E(b, "medium-electric-pole", x, c) for x in at]
        for p, q in zip(ps, ps[1:]): b.wire(p, 5, q, 5)
        # its own clock (signal-C, 1..dwell) and targets, in the pole row
        one = E(b, "constant-combinator", ox-16, c, control_behavior=constant([("signal-C", 1)])); tgt = E(b, "constant-combinator", ox-17, c, control_behavior=constant([(RECIPES.get(k, {}).get("out", k), v) for k, v in targets.items()]))
        clk = b.add("decider-combinator", ox-18, c+.5, 4, control_behavior=decider([cond("signal-C", "<", dwell_s*60, R)]+([cond("signal-W", ">", 0, G, kind="or"), cond("signal-H", ">", 0, G, kind="or")] if hold else []), [out("signal-C", nets=R)]))      # hold: the turn lasts while the machine works
        b.wire(one, 1, clk, 1); b.wire(clk, 3, clk, 1); b.wire(clk, 3, lb, 1); b.wire(clk, 4, la, 2); b.wire(tgt, 2, R1[0], 2)
        if any("signal-G" in str(r[3]) for r in recipes if isinstance(r, tuple) and len(r) > 3):       # the slow clock: signal-G beside the targets
            g1 = E(b, "constant-combinator", ox-23, c, control_behavior=constant([("signal-G", 1)])); g2 = b.add("decider-combinator", ox-24, c+.5, 4, control_behavior=decider([cond("signal-G", "<", PHASES*1200 if dwell_s == 20 else 7900)], [out("signal-G")]))
            b.wire(g1, 1, g2, 1); b.wire(g2, 3, g2, 1); b.wire(g2, 4, tgt, 2)
        # the stock comes down the row of first poles on red
        b.wire(ps[0], 1, R1[0], 1)
        s.rows[c] = me = dict(R1=R1[0], la=la, lb=lb, pole=ps[0], K=R2[0], c=c)
        for o in (c-5, c+5):
            if o in s.rows: b.wire(s.rows[o]["pole"], 1, ps[0], 1); b.wire(s.rows[o]["pole"], 5, ps[0], 5)
        if not smelt:
            f1 = s.dec(ox-15, c+1, [cond("signal-each", ">=", BIG)], [out("signal-each", 1)])
            f2 = s.dec(ox-16, c+1, [cond("signal-each", "<", BIG, R), cond("signal-each", ">", 0, R)]+([cond("signal-C", "<", dwell_s*54, G), cond("signal-each", "<", BIG, R, kind="or"), cond("signal-each", ">", 0, R), cond("signal-H", ">", 0, R)] if hold else []), [out("signal-each", nets=R)])
            b.wire(R2[0], 3, f2, 1); b.wire(f2, 1, f1, 1); me.update(recipe=f1, parts=f2)
            if hold: b.wire(la, 2, f2, 2); b.wire(f1, 4, clk, 2)      # no more parts from nine tenths of the turn on: what is begun gets done, nothing is thrown out half made
            if any(RECIPES[x[0] if isinstance(x, tuple) else x]["fl"] for x in recipes):        # signal-S beside the parts: the last seconds before a switch and the first ticks after it, valves shut
                sh = b.add("decider-combinator", ox-20, c+.5, 4, control_behavior=decider([cond("signal-C", ">", dwell_s*60-360), cond("signal-C", "<", 15, kind="or")], [out("signal-S", 1)]))
                b.wire(clk, 3, sh, 1); b.wire(sh, 4, f2, 4)
                cc = b.add("decider-combinator", ox-27, c+.5, 4, control_behavior=decider([cond("signal-C", ">", 0)], [out("signal-C")])); b.wire(sh, 1, cc, 1); b.wire(cc, 4, sh, 4)      # and the clock itself, for the valves' first window
            # patience: a recipe of fifty parts and more keeps its turn as long as robots and hand need for them (a beacon's eighty never came together in forty seconds: all went back, again and again)
            fluid = any(RECIPES[x[0] if isinstance(x, tuple) else x]["fl"] for x in recipes); size = lambda n: sum(RECIPES[n]["ing"].values())
            bigs = [n for n in (x[0] if isinstance(x, tuple) else x for x in recipes) if n in ONES and size(n) >= 50]
            if hold and bigs:
                cs = []
                for n in bigs: cs += [cond(dict(name=n, type="recipe"), ">", 0, R, kind="or"), cond("signal-C", "<", int(60*(60+size(n)/1.4)), G)]
                far = fluid and n_ > 13; pt = b.add("decider-combinator", ox-31 if far else ox-24 if fluid else ox-20, c+.5, 4, control_behavior=decider(cs[:1] and [dict(cs[0], compare_type="and")]+cs[1:], [out("signal-H", 2*BIG)]))
                b.wire(R2[13 if far else -1 if fluid else 3], 3, pt, 1); b.wire(pt, 1, pt, 3); b.wire(cc if fluid else clk, 4, pt, 2)
        return me
    def crafter(s, c, recipes, speed, targets, name, dwell_s=20, chest="requester-chest", hand="fast-inserter", reads=False, out_y=0, **kw):
        """a 3x3 crafter at column -10 with its request chest, wired to its block. kw: more entity fields"""
        m = s.row(c, recipes, speed, targets, dwell_s=dwell_s, hold=True)
        a = E(s.b, name, -11, c-1, kw.pop("direction", 0), w=3, h=3, control_behavior=dict(set_recipe=True, **(dict(read_contents=True, include_in_crafting=False, read_ingredients=True, **WORK) if reads else WORK)), **kw)
        q = E(s.b, chest, REQ_X, c, **req(circuit=True)); s.b.wire(m["recipe"], 4, a, 2); s.b.wire(m["parts"], 4, q, 2); m.update(machine=a, chest=q)
        E(s.b, hand, INS_X, c, 12); E(s.b, hand, OUT_X, c+out_y, 12); E(s.b, "passive-provider-chest", PRV_X, c+out_y); return m      # the kit holds one active chest and more need logistic-system: the plant has it, for its solid fuel
    def valve(s, pump_xy, d, fluid, dec_xy, below, early=110):
        """a pump that lets its fluid to a shared port one pulse (a tick, 20 units) at a time. The machine writes what its recipe takes and what
        it holds on one wire (red): the sum is 0 while it has another recipe, else one run's worth + its box. Open below `below`, shut near a
        switch (signal-S, green). A box takes four runs, and the pulse must fit in it, so the shared pipe is empty before the next fluid's turn.
        After the first `early` ticks of a turn it goes on only while its fluid does arrive (red over the parts' green, or signal-W: the machine works): if another fluid bars the door, a turn adds a few (a pump that finds its way blocked keeps what it took and lets all of it go at once, up to 400)
        pulses and not four hundred units, and that other fluid's own turn clears the way."""
        p = s.b.add("pump", *pump_xy, d, fluid_filter=fluid, control_behavior=dict(circuit_enabled=True, circuit_condition=dict(first_signal=sig("signal-V"), comparator=">", constant=0)))
        
        base = lambda k: [cond(fluid, ">", 0, R, kind=k), cond(fluid, "<", below, R), cond("signal-S", "=", 0, G), cond("signal-T", "=", 1, R)]
        z = s.dec(*dec_xy, base("and")+[cond("signal-C", "<", early, G)]+base("or")+[cond(fluid, ">", fluid, R, G)]+base("or")+[cond("signal-W", ">", 0, R)], [out("signal-V", 1)]); s.b.wire(z, 3, p, 1); return z
    def pulse(s, x, y, kx, ky, every=30):
        """signal-T counts 1..every on the red output: the valves' beat"""
        k = E(s.b, "constant-combinator", kx, ky, control_behavior=constant([("signal-T", 1)])); t = s.dec(x, y, [cond("signal-T", "<", every, G)], [out("signal-T")])
        s.b.wire(k, 2, t, 2); s.b.wire(t, 4, t, 2); return t
    def furnace(s, c, recipes, speed, targets, name, size=2, fuel=True, ox=0, dwell_s=20, trunk=False):
        """a furnace: its hand's filter and its requests follow the choice. A run left half fed (steel takes 5 plates, brick 2 stone) is fed up first."""
        b = s.b; m = s.row(c, recipes, speed, targets, smelt=True, ox=ox, dwell_s=dwell_s); o = ox-9 if size == 2 else ox-8
        f = E(b, name, ox-11, c-1, w=size, h=size, control_behavior=dict(read_contents=True, include_in_crafting=False))
        q = E(b, "requester-chest", ox+REQ_X, c, **req(circuit=True)); i = E(b, "inserter", ox+INS_X, c, 12, use_filters=True, control_behavior=dict(circuit_set_filters=True))
        (E(b, "inserter", o, c, 12), E(b, "passive-provider-chest", o+1, c)) if size == 2 or Brain.TRUNK else (E(b, "inserter", o-3, c+2, 0), E(b, "passive-provider-chest", o-3, c+3)); x = o+2      # size 3 gives downwards: east of it the logistic ground ends (in the old place; in row 30 of the column it ends below, at y 33, and it gives east)
        a1 = s.ari(x, c-2, "iron-plate", "%", 5, "iron-plate"); a2 = s.ari(x+1, c-2, "stone", "%", 2, "stone")
        a3 = s.ari(x+2, c-2, "signal-each", "+", 0, "signal-M"); a4 = s.ari(x+3, c-2, "signal-each", "*", 5, "signal-each")
        z1 = s.dec(x+4, c-2, [cond("signal-M", "=", 0, R), cond("signal-each", ">", 0, G)], [out("signal-each", nets=G)])
        b.wire(f, 1, a1, 1); b.wire(a1, 1, a2, 1); b.wire(a1, 4, a2, 4); b.wire(a2, 4, a3, 2); b.wire(a3, 2, a4, 2); b.wire(a3, 3, z1, 1)
        b.wire(z1, 3, a4, 3); b.wire(i, 1, q, 1)
        if fuel: k = E(b, "constant-combinator", x, c, control_behavior=constant([(FUEL[0], 5)])); b.wire(k, 1, a4, 3)
        p = E(b, "medium-electric-pole", x+2, c); j = E(b, "medium-electric-pole", ox-9, c+2); b.wire(a4, 3, j, 1); b.wire(j, 1, i, 1); b.wire(m["K"], 4, m["pole"], 2); b.wire(m["pole"], 2, j, 2); b.wire(j, 2, p, 2); b.wire(p, 2, z1, 2); b.wire(j, 5, p, 5); b.wire(m["pole"], 5, j, 5)
        if trunk or Brain.TRUNK:      # ore comes by belt at x -14: a long hand beside the other shares its filter; the chest asks for the same: with ore barred from it, stock that never moves counted as ore at hand and all three furnaces waited for copper that no longer came (63h). Barred again at 97h, a quarter of all flights: step 40 now moves dry drills in time
            b.wires.remove([i, 1, q, 1]); lh = E(b, "long-handed-inserter", ox+INS_X, c-1, 12, use_filters=True, control_behavior=dict(circuit_set_filters=True)); b.wire(lh, 1, i, 1)
            no = E(b, "constant-combinator", ox+INS_X, c+2, control_behavior=constant([("iron-ore", -BIG), ("copper-ore", -BIG)])); pas = s.ari(ox+REQ_X, c+2, "signal-each", "+", 0, "signal-each"); b.wire(i, 1, pas, 1); b.wire(no, 2, pas, 2); b.wire(pas, 4, q, 2)
        m["fpole"] = p; return m
RECIPES = {}
FUEL = ["coal"]      # step 15 turns the furnaces to solid fuel
def learn(g):
    """the recipes as the game has them: parts, seconds, the product counted for the target"""
    r = g.lua("""local o={} for n,r in pairs(prototypes.recipe) do if not r.hidden then local i,f={},{} for _,k in pairs(r.ingredients) do if k.type=='item' then i[k.name]=k.amount else f[k.name]=k.amount end end
o[n]={ing=i,fl=f,t=r.energy,out=(r.main_product and r.main_product.name) or (r.products[1] and r.products[1].name)} end end helpers.write_file('recipes.json',helpers.table_to_json(o)) rcon.print('ok')""")
    d = json.load(open(f"{g.folder}/planner/write/script-output/recipes.json"))
    for k, v in d.items(): v["ing"] = v["ing"] or {}; v["fl"] = v["fl"] or {}
    RECIPES.update(d)
def targets(g, c, **t):
    """edit the target combinator of row c, as its window lets a player do. Names with _ for -"""
    x = {0: -18.5}.get(c, -16.5)       # the plant's block stands two tiles further west
    for n, v in t.items():
        n = n.replace("_", "-")
        r = g.lua(f"local k=S.find_entity('constant-combinator',{{{x},{c+.5}}}) local s=k.get_or_create_control_behavior().get_section(1) local free for i=1,60 do local f=s.get_slot(i) if f.value and f.value.name=='{n}' then free=i break elseif not f.value and not free then free=i end end s.set_slot(free,{{value={{type='{sig(n).get('type','item')}',name='{n}',quality='normal'}},min={v}}}) rcon.print(free)")
def table(g, secs, keys, step=600):
    h = Hand(g)
    for _ in range(int(secs//step)):
        g.run(step); st = h.stock(); print(g.clock(), ' '.join(f"{k}={st.get(k,0)}" for k in keys), g.lua("rcon.print(F.current_research and F.current_research.name..' '..string.format('%.2f',F.research_progress) or 'NO RESEARCH')"), flush=True)
def bring(g, want, limit=14400):
    """wait till the network holds all of want"""
    c = " and ".join(f"n.get_item_count('{k}')>={v}" for k, v in want.items())
    return g.until(f"(function() local n=S.find_logistic_network_by_position({{8,8}},F) return {c} end)()", limit, 20, str(want))
def tidy(g, b, x0=-60, x1=-14, y0=-3, y1=33):
    """order out combinators and poles of an earlier drawing that this one no longer holds: a stale column still votes"""
    keep = " ".join(f"['{e['name']} {e['position']['x']:g} {e['position']['y']:g}']=1," for e in b.ents if x0 <= e["position"]["x"] <= x1)
    r = g.lua(f"local K={{{keep}}} local n=0 for _,e in pairs(S.find_entities_filtered{{area={{{{{x0},{y0}}},{{{x1},{y1}}}}},force=F,type={{'decider-combinator','arithmetic-combinator','constant-combinator'}}}}) do if not K[string.format('%s %g %g',e.name,e.position.x,e.position.y)] then e.order_deconstruction(F) n=n+1 end end rcon.print(n)")
    print("tidied", r)
def strip(g, b, area, kinds=("pipe", "pipe-to-ground", "pump", "inserter", "logistic-container")):
    """order out pipes, pumps, hands and out-chests inside an area that the drawing does not hold (or holds turned another way); wait till they are gone"""
    keep = " ".join(f"['{e['name']} {e['position']['x']:g} {e['position']['y']:g} {e.get('direction', 0)}']=1," for e in b.ents)
    K = ",".join(f"'{k}'" for k in kinds)
    code = f"local K={{{keep}}} local n=0 for _,e in pairs(S.find_entities_filtered{{area={area},force=F,type={{{K}}}}}) do if e.name~='storage-chest' and not K[string.format('%s %g %g %d',e.name,e.position.x,e.position.y,e.direction)] and not K[string.format('%s %g %g 0',e.name,e.position.x,e.position.y)] then e.order_deconstruction(F) n=n+1 end end "
    n = g.lua(code+"rcon.print(n)"); ok = g.until("(function() "+code.replace("e.order_deconstruction(F) ", "")+"return n==0 end)()", 600, 5, "stripped"); print("stripped", n, ok, flush=True)
def relay(g, b, rows=(0, 5, 10, 15, 20, 25, 30), everything=False, **new):
    """paste a changed drawing over what stands and keep the orders the target combinators hold now. new: rN={item: count} on top"""
    at = lambda c: f"S.find_entity('constant-combinator',{{{ {0: -18.5}.get(c, -16.5)},{c+.5}}})"
    old = {c: g.lua(f"local o={{}} local k={at(c)} if k then for _,f in pairs(k.get_or_create_control_behavior().get_section(1).filters) do if f.value then o[f.value.name]=f.min end end end rcon.print(helpers.table_to_json(o))", js=True) for c in rows}
    # only the control blocks: a paste over a live valve opens its pump for a moment and floods the shared pipe (it did at 33h32 and 40h24)
    n = g.paste(b if everything else b.part(lambda x, y, name: x < -13.9 or x > 18)); tidy(g, b)
    for c in rows:
        o = {**(old[c] if isinstance(old[c], dict) else {}), **new.get(f"r{c}", {})}
        if o: targets(g, c, **o)
    return n
SHARED = "{{{1.1,-8.9},{1.9,-2.1}},{{2.1,-8.9},{3.9,-4.1}},{{-7.9,8.1},{1.9,10.9}},{{-5.9,6.1},{1.9,7.9}}}"      # the two shared pipes, their doors and valves
def foul(g):
    """what stands in the shared pipes, doors and valves that the machine there is not using now"""
    return g.lua("local c,a=S.find_entity('chemical-plant',{.5,-.5}),S.find_entity('assembling-machine-2',{-9.5,10.5}) local s='' for i,z in pairs("+SHARED+") do local m=i<3 and c or a local r=m.get_recipe() local use={} if r then for _,k in pairs(r.ingredients) do use[k.name]=true end end for _,e in pairs(S.find_entities_filtered{name={'pipe','pump'},area=z}) do for f,n in pairs(e.get_fluid_contents()) do if n>=1 and not use[f] then s=s..e.name..' '..e.position.x..','..e.position.y..' '..f..'='..math.floor(n)..'; ' end end end end rcon.print(s)")
def purge(g):
    """the flush button of the pipe window on the two shared pipes, their doors and valves: destroys what stands there, makes nothing"""
    g.lua("for _,z in pairs("+SHARED+") do for _,e in pairs(S.find_entities_filtered{name={'pipe','pump'},area=z}) do e.clear_fluid_inside() end end")
