"""The ground as read by survey.py: at(x,y) -> code, ore, nests; and `python ground.py x0 y0 x1 y1 scale` draws it."""
import gzip, pickle, os, sys
_d = pickle.load(gzip.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "ground.bin.gz"), "rb"))
W, G, ORE, NESTS = _d["W"], _d["g"], _d["ore"], _d["nests"]
def at(x, y): return G[y-W[1]][x-W[0]]
def draw(x0, y0, x1, y1, s):
    nest = {(int(x)//s, int(y)//s) for n, x, y in NESTS if "spawner" in n}
    for y in range(y0, y1, s):
        r = ""
        for x in range(x0, x1, s):
            cs = [at(i, j) for i in range(x, min(x+s, W[2])) for j in range(y, min(y+s, W[3]))]
            os_ = [ORE[i, j][0] for i in range(x, x+s) for j in range(y, y+s) if (i, j) in ORE]
            n = len(cs)
            r += "N" if (x//s, y//s) in nest else max(set(os_), key=os_.count) if len(os_)*4 >= n or 'o' in os_ else "~" if cs.count(1)*5 >= n else "#" if 2 in cs else "T" if cs.count(3)*3 > n else "t" if cs.count(3)*12 > n else "."
        print(f"{y:5d} {r}")
    print("      " + "".join("|" if (x-x0)//s % 10 == 0 else " " for x in range(x0, x1, s)), "each | is", 10*s, "from", x0)
if __name__ == "__main__": draw(*map(int, sys.argv[1:6]))
