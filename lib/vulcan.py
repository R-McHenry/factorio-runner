"""The base on Vulcanus: one of each. Three rows as at home: chemical plant (steam from acid, carbon), assembler 2 (carbide, the foundry), foundry (melts ore out of the rocks, plates, packs).
Local cells; `at` moves the drawing to its site. No lava: volcanic rocks give tungsten, iron and copper ore, and ore melts at 50 for 500 with one calcite."""
from space import *
SITE = (36, -68)
CHEM = [("acid-neutralisation", 1, 10), ("carbon", 1, 10)]
AM2 = ["foundry", ("empty-lubricant-barrel", 1, 1), ("tungsten-carbide", 1, 10)]
FOUNDRY = ["big-mining-drill", ("metallurgic-science-pack", 1, 4, [cond("molten-copper", ">=", 400, R)]), ("copper-ore-melting", 1, 1), ("iron-ore-melting", 1, 1), ("tungsten-plate", 1, 6, [cond("molten-iron", ">=", 100, R)])]
def know(g): learn(g); RECIPES["empty-lubricant-barrel"]["out"] = "lubricant"      # the game counts the barrel as its product
def at(b, d=SITE):
    for e in b.ents: e["position"]["x"] += d[0]; e["position"]["y"] += d[1]
    return b
def base(foundry=True, lab=True):
    b = BP(); B = Brain(b); P = {}
    def pole(x, y, *to, red=False):
        P[x, y] = E(b, "medium-electric-pole", x, y)
        for t in to:
            t = P.get(t, t); b.wire(P[x, y], 5, t, 5)
            if red: b.wire(P[x, y], 1, t, 1)
        return P[x, y]
    # rows
    ch = B.crafter(0, CHEM, 1, {"steam": 15000, "carbon": 60}, "chemical-plant", dwell_s=20, direction=8)
    a2 = B.crafter(5, AM2, .75, {"foundry": 0, "lubricant": 0, "tungsten-carbide": 60}, "assembling-machine-2", dwell_s=30)
    m = B.row(15, FOUNDRY, 4, {"big-mining-drill": 0, "metallurgic-science-pack": 200, "tungsten-plate": 40, "molten-copper": 4000, "molten-iron": 2000}, dwell_s=30, hold=True); c = 15
    f = E(b, "foundry", -11, c-2, w=5, h=5, control_behavior=dict(set_recipe=True, **WORK)); q = E(b, "requester-chest", REQ_X, c, **req(circuit=True)); b.wire(m["recipe"], 4, f, 2); b.wire(m["parts"], 4, q, 2)
    E(b, "fast-inserter", INS_X, c, 12); E(b, "fast-inserter", -6, c, 12); E(b, "passive-provider-chest", -5, c)
    # power and the stock line
    pole(-15, 10, B.rows[5]["pole"], B.rows[15]["pole"], red=True); pole(-7, 6, B.rows[5]["pole"], red=True); pole(-6, 1, (-7, 6), red=True); pole(-1, 9, (-7, 6), red=True); pole(-6, 13, (-7, 6), red=True); pole(-9, 20, (-6, 13), red=True); pole(-12, 11, (-15, 10)); pole(0, -1, (-6, 1), red=True); pole(5, -2, (0, -1)); pole(7, 12, (-1, 9))
    rp = E(b, "roboport", 0, 5, w=4, h=4, control_behavior=dict(read_items_mode=1)); b.wire(rp, 1, P[-1, 9], 1)
    for x in range(4): E(b, "storage-chest", x, 11)
    # foundry: iron leaves by the west port and comes back by the west one, copper east
    pump = lambda x, y, d, fl, **k: b.add("pump", x, y, d, fluid_filter=fl, **k)
    pump(-9.5, 12, 0, "molten-iron"); pipes(b, [(-10, 10), (-14, 10), (-14, 19)]); ti = E(b, "storage-tank", -14, 20, w=3, h=3); pipes(b, [(-11, 22), (-10, 22), (-10, 20)]); pump(-9.5, 19, 0, "molten-iron")
    pump(-7.5, 12, 0, "molten-copper"); pipes(b, [(-8, 10), (-3, 10), (-3, 19)]); tc = E(b, "storage-tank", -3, 20, w=3, h=3); pipes(b, [(-4, 20), (-8, 20)]); pump(-7.5, 19, 0, "molten-copper")
    b.wire(ti, 1, P[-9, 20], 1); b.wire(tc, 1, P[-9, 20], 1)
    # acid: down the west side to both machines; assembler 2 has one door for acid and lubricant, each behind a pump that runs with its own recipe
    pipes(b, [(-6, -8), (-14, -8), (-14, 3), (-13, 3)]); pipes(b, [(-13, 2), (-11, 2)]); pipes(b, [(-10, 3), (-10, 3)])
    on = lambda r: dict(control_behavior=dict(circuit_enabled=True, circuit_condition=dict(first_signal=dict(name=r, type="recipe"), comparator=">", constant=0)))
    pa = pump(-11, 3.5, 4, "sulfuric-acid", **on("tungsten-carbide")); pl = pump(-8, 3.5, 12, "lubricant", **on("foundry")); b.wire(a2["machine"], 2, pa, 2); b.wire(a2["machine"], 2, pl, 2)
    pipes(b, [(-10, 7), (-6, 7), (-6, 8)]); tl = E(b, "storage-tank", -5, 6, 4, w=3, h=3); pipes(b, [(-3, 5), (-3, 3), (-7, 3)]); b.wire(tl, 1, P[-7, 6], 1)
    # steam
    pipes(b, [(-9, -2), (-9, -3), (1, -3)]); ts = E(b, "storage-tank", 2, -5, 4, w=3, h=3); pipes(b, [(5, -5), (5, -5)]); E(b, "steam-turbine", 6, -6, 4, w=5, h=3); b.wire(ts, 1, P[0, -1], 1)
    if lab: E(b, "lab", 8, 14, w=3, h=3); E(b, "inserter", 11, 15, 4); E(b, "requester-chest", 12, 15, **req({f"{k}-science-pack": 10 for k in ("automation", "logistic", "chemical", "space", "metallurgic")}))
    pole(12, 13, (7, 12))
    for x, y in ((6, 18), (9, 18), (12, 18), (6, 21), (9, 21), (12, 21)): E(b, "solar-panel", x, y, w=3, h=3)
    pole(15, 17, (12, 13)); 
    return b if foundry else b.part(lambda x, y, n: n != "foundry")
TX = -16.5
def vset(g, row, d=SITE, **t):
    """the target combinator of a row there"""
    for n, v in t.items():
        n = n.replace("_", "-"); g.lua(f"local k=game.surfaces.vulcanus.find_entity('constant-combinator',{{{TX+d[0]},{row+.5+d[1]}}}) local s=k.get_or_create_control_behavior().get_section(1) local free for i=1,60 do local f=s.get_slot(i) if f.value and f.value.name=='{n}' then free=i break elseif not f.value and not free then free=i end end s.set_slot(free,{{value={{type='{sig(n).get('type','item')}',name='{n}',quality='normal'}},min={v}}})")
def acid(b, x, y):
    """the well at x,y (its centre, world cells): pumpjack, pipe to the base's corner; caller gives the way"""
    E(b, "pumpjack", int(x-1.5), int(y-1.5), w=3, h=3); return b
def door(g, d=SITE):
    """the flush button on assembler 2's door and the acid pump, before the one foundry is made: acid stands there"""
    g.lua(f"local s=game.surfaces.vulcanus for _,p in pairs{{{{'pipe',-9.5,3.5}},{{'pump',-11,3.5}}}} do local e=s.find_entity(p[1],{{p[2]+{d[0]},p[3]+{d[1]}}}) if e then e.clear_fluid_inside() end end")
