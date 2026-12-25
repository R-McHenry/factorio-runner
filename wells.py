"""The far wells get roboports. They hung on one line of poles 170 tiles outside every robot's reach: one big pole gone (181,233) and the house was dark an hour later, twice (60:30, 62:00)."""
from s22_walls import *
PORTS_S = [(193, 106), (193, 153), (193, 200)]
def draw(r):
    no = power.taken(r, 150, 60, 230, 262); S = Sheet2(); got = []
    for x, y in PORTS_S:
        c = sorted(((a - x) ** 2 + (b - y) ** 2, a, b) for a in range(x - 6, x + 7) for b in range(y - 6, y + 4) if not {(a + i, b + j) for i in range(-1, 5) for j in range(-1, 5)} & no)
        _, a, b = c[0]; S.tile("roboport", a, b); no |= {(a + i, b + j) for i in range(4) for j in range(4)}; p = S.tile(MP, a - 1, b + 1); no.add((a - 1, b + 1)); got.append((a + 2, b + 2))
        big_ = min(((q[0] - p[1]) ** 2 + (q[1] - p[2]) ** 2, q) for q in r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='big-electric-pole',area={{180,60},{200,240}}}) do o[#o+1]={e.position.x,e.position.y} end return o"))[1]
        tx, ty = int(p[1] - .5), int(p[2] - .5); last = p
        while (tx + .5 - big_[0]) ** 2 + (ty + .5 - big_[1]) ** 2 > 80:
            q = min(((u, v) for u in range(tx - 8, tx + 9) for v in range(ty - 8, ty + 9) if (u - tx) ** 2 + (v - ty) ** 2 <= 72 and (u, v) not in no), key=lambda q: (q[0] + .5 - big_[0]) ** 2 + (q[1] + .5 - big_[1]) ** 2)
            k = S.tile(MP, *q); S.wire(last, k); last = k; no.add(q); tx, ty = q
        S.wire(last, S.put("big-electric-pole", *big_))
    try: beads(S, no - {(187, 224)}, (187, 224), [(198, 224), (198, 210)], {1: [215]}, n=3, east=True)
    except SystemExit as e: print(e)
    return S, got
if __name__ == "__main__":
    r = Run(log=False)
    if sys.argv[1] != "live": r.load(sys.argv[1])
    S, got = draw(r); print(got, S.bill())
    if len(sys.argv) > 2: r.lay(S, "roboports to the wells")
