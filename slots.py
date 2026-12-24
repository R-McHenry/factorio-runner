"""slots.py: which places of every ring are free."""
import sys, importlib
m = sys.argv[1] if len(sys.argv) > 1 else "tune"
M = importlib.import_module(m); w = getattr(M, "all_" + m)()
for n in ("r1", "r2", "r3", "r4"):
    r = getattr(w, n, None)
    if not r: continue
    for row, dy in (("T", -3), ("U", 3), ("L", 9), ("B", 15)):
        fr = []
        for k in range(r.n + 1):
            x = r.xc(k); y = r.y0 + dy
            ys = {"T": range(-4, 0), "U": range(1, 7), "L": range(6, 12), "B": range(13, 17)}[row]
            occ = [(a, r.y0 + b) for a in range(x - 1, x + 2) for b in ys if (a, r.y0 + b) in w.at and w.at[a, r.y0 + b].name != "medium-electric-pole" and "chest" not in w.at[a, r.y0 + b].name]
            if not occ: fr.append(k)
        print(n, row, "free", fr)
