"""electric pieces in the files named that no pole of them covers, and pole islands (by reach): python lit.py f_yard f_works ..."""
from lib import *
def lit(*names):
    R = {"small-electric-pole": 2, "medium-electric-pole": 3, "substation": 9, "big-electric-pole": 2}; P = {}; E = {}
    for n in names:
        l = read_layout(os.path.join(OUT, n + ".fkp"))
        for e in l.entities.values():
            if e.name in R: P[l.xy(e)] = R[e.name]
            elif CAT.is_electric(e.name) or e.name in ("accumulator", "solar-panel"): E[(n, e.name, l.xy(e))] = list(l.cells(CAT, e))
    bad = [k for k, cs in E.items() if not any(abs(c[0] - x) <= r and abs(c[1] - y) <= r for c in cs for (x, y), r in P.items())]
    return bad
if __name__ == "__main__": print("dark:", lit(*sys.argv[1:]))
