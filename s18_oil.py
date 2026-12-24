"""Stage 18: oil. The three wells at home are down to 22% each; the field at 180,240 gives ten times as much. A pipe under everything brings it home
(250 tiles: one pipeline may span 320), where both refineries stood idle nine minutes in ten."""
from s17_order import *
from fk.api import read_layout
import works
FIELD = (176, 238)
def pipe(r):
    S = Sheet2(); no = power.taken(r, -20, -40, 215, 255) | {(62, 14)}; power.deep(S, no, (18, -12), (18, -3), (62, -3), (62, 59), (186, 59), (186, 223)); return S          # inside the line of guns, then half way between two nests, out of their worms' reach
def wires_out(r):
    """Big poles beside the pipe, from the lasers at 166,66 to the wells."""
    no = power.taken(r, 170, 50, 215, 80); mx, my = 190.5, 65.5          # the medium pole of the lasers there
    x, y = max(((x, y) for x in range(180, 200) for y in range(62, 76) if (x - mx) ** 2 + (y - my) ** 2 <= 72 and all((x + i, y + j) not in no for i in (-1, 0) for j in (-1, 0))), key=lambda p: p[1])
    S = Sheet2(); k = big(S, [(x, y)] + [(189, v) for v in (86, 112, 138, 164, 190, 214)] + [(181, 233)]); S.wire(k[0], S.put(MP, mx, my)); return S
WAY = [(187, 64), (187, 82), (187, 100), (187, 118), (187, 136), (187, 154), (187, 172), (187, 190), (187, 207), (187, 222), (174, 228), (176, 240), (190, 238), (184, 252)]
def oil(r, sp, w, g):
    fields = {l.item: l.count for l in __import__("scripts.bill", fromlist=["bill_of"]).bill_of(read_layout("out/oilfield2.fkp")).lines}
    P, B = pipe(r), wires_out(r); need = Counter(bill(P)); need.update(bill(B)); need.update(fields); need.update({"gun-turret": 32, "piercing-rounds-magazine": 320}); r.say("oil wants", dict(need))
    w.want = {**{k: n for k, n in need.items()}, "rocket": 400, "repair-pack": 40}; w.until(lambda: g.shots() >= 280 and all(r.stock(k) >= n for k, n in need.items()), "parts and rockets for the oil", limit=150 * MIN, hook=g.look) if not g.busy else None; r.save("s18a") if not g.busy else None
    g.heal()
    g.busy = True; r.lay(P, "the pipe"); r.lay(B, "its poles"); r.paste("out/oilfield2.fkp", "the wells"); G = Sheet2(); G.merge(turrets(cluster(172, 226, 16, 8))); G.merge(turrets(cluster(182, 252, 16, 8))); r.lay(G, "guns at the wells")
    g.heal(); crew(r, sp); want = Counter({k: v for k, v in bill_of_ghosts(r, 15, -15, 215, 260).items()}); want["piercing-rounds-magazine"] = 320; want["rocket"] = min(400, r.stock("rocket")); sp.load(dict(want), limit=8 * MIN); g.tubes(); sp.bold = 14; sp.walk((120, 24), (204, 30)); r.say("rockets", g.rockets()); sp.build(WAY); r.say("left", bill_of_ghosts(r, 15, -15, 215, 260)); works.join(r, ((181, 233), (180.5, 238.5))); sp.crew_in(); sp.walk((14, 4)); r.save("s18b")
if __name__ == "__main__":
    a = sys.argv[1]; r, sp, w, g = begin17(a); g.busy = a == "s18a"
    if a == "live": g.sheets["depots"] = depot_yard
    oil(r, sp, w, g)
