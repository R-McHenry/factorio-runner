"""Still more accumulators on Fulgora's little island, 2 by 2 into whatever is free under standing substations (map/fulgora_built2.txt, a chart of the played island). Writes out/store2.fkp."""
import os
H = os.path.dirname(os.path.abspath(__file__)); G = {}
for l in open(H + "/map/fulgora_built2.txt"):
    if l.strip()[:1] == "-":
        y, r = l.split(); G.update({(-72 + k, int(y)): c for k, c in enumerate(r)})
SUBS = [(-65, -92), (-56, -113), (-56, -101), (-35, -86), (-48, -92), (-41, -72), (-35, -115), (-33, -103), (-45, -90), (-32, -89)]
took, out = {(x, y) for x in range(-54, -40) for y in range(-82, -70)} | {(x, y) for x in range(-62, -55) for y in range(-92, -83)}, []      # the silo and its chests, the pad's hands
for bx in ((-74, -126, -20, -84), (-42, -79, -26, -73)):
    for y in range(bx[1], bx[3], 2):
        for x in range(bx[0], bx[2]):
            c = [(x + i, y + j) for i in (0, 1) for j in (0, 1)]
            if all(G.get(p) == "." and p not in took and p[0] <= bx[2] and p[1] <= bx[3] for p in c) and any(max(abs(x + 1 - a), abs(y + 1 - b)) <= 9 for a, b in SUBS): took.update(c); out.append((x + 1, y + 1))
open(H + "/out/store2.fkp", "w").write("fkp 3 flat\ncover w\n" + "".join(f"e +w/a_{k} accumulator {x},{y}\n" for k, (x, y) in enumerate(out))); print(len(out), "accumulators")
