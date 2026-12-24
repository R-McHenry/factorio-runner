"""Step 3: the electric drill on iron and the burner drill on coal, each with a belt into the network; packs to the circuit network.
Limits so far: one electric drill, one burner drill."""
import sys; sys.path.insert(0, 'challenge/lib')
from base import *
exec(open('challenge/02_red.py').read().split('if __name__')[0])
def capped(item, n): return dict(control_behavior=dict(connect_to_logistic_network=True, logistic_condition=dict(first_signal=sig(item), comparator="<", constant=n)))
def join(b, x, y): return E(b, "medium-electric-pole", x, y)            # a pole that stands, pasted over itself for its wire
def iron():
    b = BP()
    E(b, "electric-mining-drill", -15, 73, w=3, h=3); belt(b, [(-14, 72), (-14, 33)])
    E(b, "inserter", -14, 32, 8, **capped("iron-ore", 1000)); E(b, "passive-provider-chest", -14, 31)
    c = [(-9, 22), (-9, 27), (-12, 35), (-12, 44), (-12, 53), (-12, 62), (-12, 71)]; poles(b, c, links=list(zip(c, c[1:]))); return b
def coal():
    b = BP()
    E(b, "burner-mining-drill", 46, 51, w=2, h=2); belt(b, [(46, 50), (46, 49), (47, 49), (47, 32), (33, 32)])
    E(b, "inserter", 47, 50, 0); E(b, "inserter", 32, 32, 4, **capped("coal", 600)); E(b, "passive-provider-chest", 31, 32)
    c = [(-1, 24), (6, 29), (15, 29), (24, 29), (31, 34), (40, 34), (45, 41), (45, 48)]; poles(b, c, links=list(zip(c, c[1:]))); return b
def spider(g, x, y, wait=60):
    g.lua(f"local s=S.find_entities_filtered{{name='spidertron'}}[1] s.autopilot_destination={{{x},{y}}}"); g.run(wait)
def load(g, items):
    p = g.lua("local s=S.find_entities_filtered{name='spidertron'}[1] rcon.print(math.floor(s.position.x)..','..math.floor(s.position.y))")
    for n, c in items.items():
        print(g.fk("carry", n, str(c), "in", "@"+p, "--sim")[-200:].strip())
        g.until(f"S.find_entities_filtered{{name='spidertron'}}[1].get_item_count('{n}')>={c}", 240, 5, f"{n} aboard")
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); h = Hand(g)
    load(g, {"electric-mining-drill": 1, "transport-belt": 14, "medium-electric-pole": 2})
    n = g.paste(iron()); g.paste(coal()); spider(g, -7, 67, 150)
    print(h.status()); print(g.clock())
    print(g.fk("carry", "coal", "5", "in", "@46,51", "--sim")[-200:])
    spider(g, 14, 4, 60); g.save("s03a")
    h.request(-1, 27, {"automation-science-pack": 6, "logistic-science-pack": 6})
    h.research("logistic-science-pack", "steel-processing", "circuit-network")
    packs(h, "logistic-science-pack", lot=15); packs(h, "steel-processing", lot=15)
    packs(h, "circuit-network", ("automation-science-pack", "logistic-science-pack"), lot=10)
    print(h.status()); print(g.clock(), h.stock()); g.save("s03")
