"""leaks.py: belts of one layout that point into a belt of another, and hands that drop on a strange belt: roads that would mix. Reads out/*.fkp"""
import glob, os
D = {"N": (0, -1), "E": (1, 0), "S": (0, 1), "W": (-1, 0)}
B, H = {}, []
for n in "feed1 feed2 oil metal2 sci roads road2 labrows fnd1 pad".split():
    for l in open(f"{os.path.dirname(os.path.abspath(__file__))}/out/{n}.fkp"):
        w = l.split()
        if w[:1] != ["e"]: continue
        x, y = map(int, w[3].split(",")); d = next((t for t in w[4:] if t in D), "N")
        if "belt" in w[2] and "ug=in" not in l: B[(x, y)] = (n, d, "ug=out" in l, w[1])
        elif "belt" in w[2]: B[(x, y)] = (n, d, None, w[1])
for (x, y), (n, d, ug, k) in sorted(B.items()):
    if ug is None: continue
    t = (x + D[d][0], y + D[d][1])
    if t in B and B[t][0] != n and D[B[t][1]] != (-D[d][0], -D[d][1]): print(n, k, (x, y), d, "->", B[t][0], t, B[t][1])
