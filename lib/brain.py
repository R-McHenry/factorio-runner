"""The control block: which recipe a machine runs, decided by circuit from the network's stock.

A machine's block lies west of its row, five tiles high, one column a recipe, the highest priority next to the machine:
  stage 1  stock (red, from the roboport) under the target (green, from the target combinator) and parts in stock -> signal-P = 2^k
  stage 2  the held P has k as its highest bit -> the recipe's own signal x 1,000,000, and its parts x a batch
Between the two a latch passes P on once a clock turn, so a machine keeps a recipe for at least DWELL ticks.
Behind stage 2 two filters part the recipe (to the machine) from the parts (to its request chest)."""
from base import *
BIG = 1000000
class Brain:
    def __init__(s, b): s.b, s.rows = b, {}
    def dec(s, x, y, conds, outs): return s.b.add("decider-combinator", x+.5, y+1, 0, control_behavior=decider(conds, outs))
    def ari(s, x, y, a, op, c, o): return s.b.add("arithmetic-combinator", x+.5, y+1, 0, control_behavior=dict(arithmetic_conditions=dict(first_signal=sig(a), operation=op, second_constant=c, output_signal=sig(o))))
    def row(s, c, recipes, speed, targets, smelt=False, dwell_s=20):
        """recipes: names, best first (or (name, floor, batch)); c the machine's centre row. Returns ids."""
        b, n, oc = s.b, len(recipes), 4 if smelt else 3; R1, R2, p1, p2 = [], [], None, None
        for i, rec in enumerate(recipes):
            name, floor, batch = rec if isinstance(rec, tuple) else (rec, 2, None)
            r = RECIPES[name]; k = n-1-i; x = -17-i
            if batch is None: batch = max(2, min(40, int(dwell_s*1.0*speed/r["t"])+1))
            batch = min([batch]+[max(1, 200//q) for q in r["ing"].values()])
            a = s.dec(x, c-2, [cond(r["out"], "<", r["out"], R, G)]+[cond(p, ">=", max(1, q*floor), R) for p, q in r["ing"].items()], [out("signal-P", 2**k)])
            top = [cond("signal-P", ">=", 2**k, G)]+([cond("signal-P", "<", 2**(k+1), G)] if k < 30 else [])
            z = s.dec(x, c+1, top, ([] if smelt else [out(name, BIG)])+[out(p, q*batch) for p, q in r["ing"].items()])
            if R1: b.wire(R1[-1], 1, a, 1); b.wire(R1[-1], 2, a, 2); b.wire(R1[-1], 3, a, 3); b.wire(R2[-1], 2, z, 2); b.wire(R2[-1], oc, z, oc)
            R1.append(a); R2.append(z)
        la = s.dec(-15, c-2, [cond("signal-C", "=", 1, G)], [out("signal-P", nets=R)])      # green shows the clock a tick after red does,
        lb = s.dec(-16, c-2, [cond("signal-C", "!=", 2, R)], [out("signal-P", nets=G)])     # so 1 there and 2 here are the same tick: no gap
        b.wire(R1[0], 3, la, 1); b.wire(la, 4, lb, 4); b.wire(lb, 4, lb, 2); b.wire(lb, 4, R2[0], 2)
        ps = [E(b, "medium-electric-pole", x, c) for x in range(-15, -17-n-2, -7)]
        for p, q in zip(ps, ps[1:]): b.wire(p, 5, q, 5)
        # its own clock (signal-C, 1..dwell) and targets, in the pole row
        one = E(b, "constant-combinator", -16, c, control_behavior=constant([("signal-C", 1)])); tgt = E(b, "constant-combinator", -17, c, control_behavior=constant([(RECIPES[k]["out"], v) for k, v in targets.items()]))
        clk = b.add("decider-combinator", -18, c+.5, 4, control_behavior=decider([cond("signal-C", "<", dwell_s*60)], [out("signal-C")]))
        b.wire(one, 1, clk, 1); b.wire(clk, 3, clk, 1); b.wire(clk, 3, lb, 1); b.wire(clk, 4, la, 2); b.wire(tgt, 2, R1[0], 2)
        # the stock comes down the row of first poles on red
        b.wire(ps[0], 1, R1[0], 1)
        s.rows[c] = me = dict(R1=R1[0], la=la, lb=lb, pole=ps[0], K=R2[0], c=c)
        for o in (c-5, c+5):
            if o in s.rows: b.wire(s.rows[o]["pole"], 1, ps[0], 1); b.wire(s.rows[o]["pole"], 5, ps[0], 5)
        if not smelt:
            f1 = s.dec(-15, c+1, [cond("signal-each", ">=", BIG)], [out("signal-each", 1)])
            f2 = s.dec(-16, c+1, [cond("signal-each", "<", BIG), cond("signal-each", ">", 0)], [out("signal-each")])
            b.wire(R2[0], 3, f2, 1); b.wire(f2, 1, f1, 1); me.update(recipe=f1, parts=f2)
        return me
    def crafter(s, c, recipes, speed, targets, name, chest="requester-chest", hand="fast-inserter", **kw):
        """a 3x3 crafter at column -10 with its request chest, wired to its block. kw: more entity fields"""
        m = s.row(c, recipes, speed, targets)
        a = E(s.b, name, -11, c-1, w=3, h=3, control_behavior=dict(set_recipe=True), **kw)
        q = E(s.b, chest, REQ_X, c, **req(circuit=True)); s.b.wire(m["recipe"], 4, a, 2); s.b.wire(m["parts"], 4, q, 2)
        E(s.b, hand, INS_X, c, 12); E(s.b, hand, OUT_X, c, 12); E(s.b, "passive-provider-chest", PRV_X, c); return m
    def furnace(s, c, recipes, speed, targets, name, size=2, fuel=True):
        """a furnace: its hand's filter and its requests follow the choice. A run left half fed (steel takes 5 plates, brick 2 stone) is fed up first."""
        b = s.b; m = s.row(c, recipes, speed, targets, smelt=True); o = -9 if size == 2 else -8
        f = E(b, name, -11, c-1, w=size, h=size, control_behavior=dict(read_contents=True, include_in_crafting=False))
        q = E(b, "requester-chest", REQ_X, c, **req(circuit=True)); i = E(b, "inserter", INS_X, c, 12, use_filters=True, control_behavior=dict(circuit_set_filters=True))
        E(b, "inserter", o, c, 12); E(b, "passive-provider-chest", o+1, c); x = o+2
        a1 = s.ari(x, c-2, "iron-plate", "%", 5, "iron-plate"); a2 = s.ari(x+1, c-2, "stone", "%", 2, "stone")
        a3 = s.ari(x+2, c-2, "signal-each", "+", 0, "signal-M"); a4 = s.ari(x+3, c-2, "signal-each", "*", 5, "signal-each")
        z1 = s.dec(x+4, c-2, [cond("signal-M", "=", 0, R), cond("signal-each", ">", 0, G)], [out("signal-each", nets=G)])
        b.wire(f, 1, a1, 1); b.wire(a1, 1, a2, 1); b.wire(a1, 4, a2, 4); b.wire(a2, 4, a3, 2); b.wire(a3, 2, a4, 2); b.wire(a3, 3, z1, 1)
        b.wire(z1, 3, a4, 3); b.wire(a4, 3, i, 1); b.wire(i, 1, q, 1)
        if fuel: k = E(b, "constant-combinator", x, c, control_behavior=constant([("coal", 5)])); b.wire(k, 1, a4, 3)
        p = E(b, "medium-electric-pole", x+2, c); j = E(b, "medium-electric-pole", -9, c+2); b.wire(m["K"], 4, m["pole"], 2); b.wire(m["pole"], 2, j, 2); b.wire(j, 2, p, 2); b.wire(p, 2, z1, 2); b.wire(j, 5, p, 5); b.wire(m["pole"], 5, j, 5)
        m["fpole"] = p; return m
RECIPES = {}
def learn(g):
    """the recipes as the game has them: parts, seconds, the product counted for the target"""
    r = g.lua("""local o={} for n,r in pairs(prototypes.recipe) do if not r.hidden then local i,f={},{} for _,k in pairs(r.ingredients) do if k.type=='item' then i[k.name]=k.amount else f[k.name]=k.amount end end
o[n]={ing=i,fl=f,t=r.energy,out=(r.main_product and r.main_product.name) or (r.products[1] and r.products[1].name)} end end helpers.write_file('recipes.json',helpers.table_to_json(o)) rcon.print('ok')""")
    d = json.load(open(f"{g.folder}/planner/write/script-output/recipes.json"))
    for k, v in d.items(): v["ing"] = v["ing"] or {}; v["fl"] = v["fl"] or {}
    RECIPES.update(d)
