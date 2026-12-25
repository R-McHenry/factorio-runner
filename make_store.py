"""More accumulators on Fulgora's little island, 2 by 2 into whatever is free under standing substations (map/fulgora_built.txt, a chart of the played island). Writes out/store.fkp."""
import os
H = os.path.dirname(os.path.abspath(__file__)); G = {}
for l in open(H + "/map/fulgora_built.txt"):
    if l.strip()[:1] == "-":
        y, r = l.split(); G.update({(-72 + k, int(y)): c for k, c in enumerate(r)})
SUBS = [(-65, -92), (-56, -113), (-56, -101), (-35, -86), (-48, -92), (-45, -90), (-32, -89)]
took, out = set(), []
for bx in ((-72, -99, -64, -94), (-66, -123, -47, -120), (-33, -83, -26, -77), (-55, -96, -49, -93)):
    for y in range(bx[1], bx[3], 2):
        for x in range(bx[0], bx[2]):
            c = [(x + i, y + j) for i in (0, 1) for j in (0, 1)]
            if all(G.get(p) == "." and p not in took and p[0] <= bx[2] and p[1] <= bx[3] for p in c) and any(max(abs(x + 1 - a), abs(y + 1 - b)) <= 9 for a, b in SUBS): took.update(c); out.append((x + 1, y + 1))
open(H + "/out/store.fkp", "w").write("fkp 3 flat\ncover w\n" + "".join(f"e +w/a_{k} accumulator {x},{y}\n" for k, (x, y) in enumerate(out))); print(len(out), "accumulators")
