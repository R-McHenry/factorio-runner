"""Stage 18: oil. The three wells at home are down to 22% each; the field at 180,240 gives ten times as much. A pipe under everything brings it home
(250 tiles: one pipeline may span 320), where both refineries stood idle nine minutes in ten."""
from s17_order import *
from fk.api import read_layout
import works
FIELD = (176, 238)
def pipe(r):
    S = Sheet2(); no = power.taken(r, -20, -40, 215, 255); power.deep(S, no, (18, -12), (18, -3), (74, -3), (74, 110), (158, 110), (158, 230)); S.tile("pipe", 159, 230); return S
def wires_out(r):
    """Big poles beside the pipe, from the lasers at 166,66 to the wells."""
    no = power.taken(r, 140, 50, 215, 80); mx, my = 160.5, 58.5          # the medium pole of the lasers there
    x, y = max(((x, y) for x in range(150, 172) for y in range(58, 72) if (x - mx) ** 2 + (y - my) ** 2 <= 72 and all((x + i, y + j) not in no for i in (-1, 0) for j in (-1, 0))), key=lambda p: p[1])
    S = Sheet2(); k = big(S, [(x, y)] + [(162, v) for v in (90, 116, 142, 168, 194, 216)] + [(167, 236)]); S.wire(k[0], S.put(MP, mx, my)); return S
WAY = [(74, 40), (74, 62), (74, 84), (78, 106), (98, 108), (118, 108), (138, 108), (156, 112), (160, 130), (160, 150), (160, 170), (160, 190), (160, 210), (162, 228), (176, 240), (190, 238), (176, 226), (184, 252)]
def oil(r, sp, w, g):
    fields = {l.item: l.count for l in __import__("scripts.bill", fromlist=["bill_of"]).bill_of(read_layout("out/oilfield2.fkp")).lines}
    P, B = pipe(r), wires_out(r); need = Counter(bill(P)); need.update(bill(B)); need.update(fields); need.update({"gun-turret": 32, "piercing-rounds-magazine": 320}); r.say("oil wants", dict(need))
    w.want = {**{k: n for k, n in need.items()}, "rocket": 500, "repair-pack": 40}; w.until(lambda: g.shots() >= 330 and all(r.stock(k) >= n for k, n in need.items()), "parts and rockets for the oil", limit=150 * MIN, hook=g.look); r.save("s18a")
    g.sites += [(150, 200), (176, 238)]; g.pause.clear(); g.heal(); q = g.around(142, 207, 25)
    if q: g.strike(q[0])
    r.lay(P, "the pipe"); r.lay(B, "its poles"); r.paste("out/oilfield2.fkp", "the wells"); G = Sheet2(); G.merge(turrets(cluster(176, 226, 16, 8))); G.merge(turrets(cluster(182, 252, 16, 8))); r.lay(G, "guns at the wells")
    g.heal(); crew(r, sp); want = Counter({k: v for k, v in bill_of_ghosts(r, 15, -15, 215, 260).items()}); want["piercing-rounds-magazine"] = 320; sp.load(dict(want), limit=8 * MIN); sp.build(WAY); r.say("left", bill_of_ghosts(r, 15, -15, 215, 260)); works.join(r, ((167, 236), (172.5, 240.5))); sp.crew_in(); sp.walk((14, 4)); r.save("s18b")
if __name__ == "__main__":
    a = sys.argv[1]; r, sp, w, g = begin17(a)
    if a == "live": g.sheets["depots"] = depot_yard
    oil(r, sp, w, g)
