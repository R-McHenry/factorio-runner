"""Step 8: one pumpjack, one refinery on basic oil, one chemical plant that turns between plastic and sulfur. No pump needed:
the plant's left port is always water; a recipe of one fluid takes it at either port, so gas stands at the right one."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; s7 = importlib.import_module("07_second")
from brain import *
CHEM = ["sulfur", "plastic-bar"]; TC = {"sulfur": 20, "plastic-bar": 60}
CX, CY = 0, -1
def oil(b, B, chem=CHEM, tc=TC, refine="basic-oil-processing"):
    E(b, "pumpjack", 15, -11, w=3, h=3); pipes(b, [(17, -12), (17, -22), (8, -22), (8, -20)])
    E(b, "oil-refinery", 7, -19, 8, w=5, h=5, recipe=refine)
    pipes(b, [(7, -14), (7, -4), (1, -4), (1, -3)]); pipes(b, [(-12, -8), (-1, -8), (-1, -3)])
    m = B.row(0, chem, 1, tc, ox=-2)
    a = E(b, "chemical-plant", CX-1, CY-1, w=3, h=3, control_behavior=dict(set_recipe=True))
    q = E(b, "requester-chest", CX-3, CY, **req(circuit=True)); E(b, "inserter", CX-2, CY, 12); E(b, "inserter", CX+2, CY, 12); E(b, "passive-provider-chest", CX+3, CY)
    c = [(-9, 7), (-9, -1), (-4, 1), (4, 1)]; d = [(12, 7), (13, -1), (13, -10), (5, -14)]
    P = {p: E(b, "medium-electric-pole", *p) for p in c[1:]+d+[(-13, 1)]}
    for u, v in list(zip(c[1:], c[2:]))+list(zip(d, d[1:])): b.wire(P[u], 5, P[v], 5)
    b.wire(m["pole"], 5, P[(-9, -1)], 5)
    b.wire(m["recipe"], 3, P[(-13, 1)], 1); b.wire(m["parts"], 4, P[(-13, 1)], 2); b.wire(P[(-13, 1)], 5, P[(-9, -1)], 5)
    for k in (1, 2): b.wire(P[(-13, 1)], k, P[(-9, -1)], k); b.wire(P[(-9, -1)], k, P[(-4, 1)], k)
    b.wire(P[(-4, 1)], 1, a, 1); b.wire(P[(-4, 1)], 2, q, 2)
def whole():
    b = BP(); B = s7.rows(b); s7.stockwire(b, B); oil(b, B); return b
NEED = {"pumpjack": 1, "oil-refinery": 1, "chemical-plant": 1}
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); h = Hand(g); learn(g); b = whole(); free = len(sys.argv) > 2
    # a paste writes the target combinators anew, so what is ordered for the building is said after it
    def order(**k): targets(g, 5, decider_combinator=10, constant_combinator=3, steel_furnace=0 if g.lua('rcon.print(S.count_entities_filtered{name="steel-furnace"})') == '1' else 1); targets(g, 20, stone_brick=20, steel_plate=25); targets(g, 10, **k)
    if not free:
        h.research("fluid-handling", "oil-gathering", "research-speed-1", "research-speed-2"); g.paste(b); tidy(g, b); order()
        g.until("F.technologies['oil-gathering'].researched", 36000, 60)
    g.paste(b, free=free); tidy(g, b); order(pumpjack=1); g.until("F.technologies['oil-processing'].researched", 7200, 30, "oil found")
    g.paste(b, free=free); order(pumpjack=0, oil_refinery=1, chemical_plant=1); built(g, 9000, "oil works")
    targets(g, 10, oil_refinery=0, chemical_plant=0); targets(g, 5, decider_combinator=2, constant_combinator=1); targets(g, 20, stone_brick=0, steel_plate=0); targets(g, 5, steel_furnace=0)
    h.research("plastics", "sulfur-processing", "advanced-circuit", "chemical-science-pack", "research-speed-1", "research-speed-2"); g.save("s08"); table(g, 3000, s7.KEYS+["plastic-bar", "sulfur"])
    h.research("chemical-science-pack", "research-speed-1", "research-speed-2", "concrete", "battery", "flammables", "modules"); table(g, 36000, s7.KEYS+["plastic-bar", "sulfur"], 1800); g.save("s08b")
