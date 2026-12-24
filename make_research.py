"""Writes research.txt's tail: what can be reached with packs made in space, cheapest first (blue counts three, yellow six), the stone technologies apart.
python challenge/make_research.py [HAVE,HAVE...]   needs the prototype dump in /tmp/dump (factorio --dump-data)"""
import sys; sys.path.insert(0, "/tmp/dump")
from t import T
OK = {"automation", "logistic", "chemical", "utility", "space", "military", "production"}; W = {"automation": .3, "logistic": .4, "chemical": 3, "utility": 6, "space": 1, "military": 3, "production": 5}
packs = lambda n: [i[0].replace("-science-pack", "") for i in T[n]["unit"]["ingredients"]] if T[n].get("unit") else None
NO = {"asteroid-reprocessing", "advanced-asteroid-processing", "bioflux-processing", "uranium-processing", "nuclear-power"}
memo = {}
def reach(n):
    if n in memo: return memo[n]
    memo[n] = False; t = T[n]; p = packs(n); r = n not in NO and all(reach(q) for q in t.get("prerequisites", []))
    r = r and (set(p) <= OK and bool(t["unit"].get("count")) if p is not None else t["research_trigger"]["type"] in ("craft-item", "build-entity", "create-space-platform") or n in ("oil-processing", "calcite-processing"))
    memo[n] = r; return r
def stone(n):
    p = packs(n); return 0 if not p else T[n]["unit"]["count"] * (10 * ("military" in p) + 35 / 3 * ("production" in p))
def cost(n):
    p = packs(n); return 0 if not p else T[n]["unit"]["count"] * sum(W[x] for x in p)
def line(n, have, seen=None):
    seen = seen if seen is not None else []
    for q in T[n].get("prerequisites", []):
        if q not in have and q not in seen: line(q, have, seen)
    if n not in have and n not in seen: seen.append(n)
    return seen
def order(goal, have):
    out = []; goal = set(goal) - have
    while goal:
        n = min(goal, key=lambda g: (sum(cost(x) for x in line(g, have)) / len(line(g, have)), g))
        for x in line(n, have): out.append(x); have.add(x); goal.discard(x)
    return out
if __name__ == "__main__":
    have = set(sys.argv[1].split(",")) if len(sys.argv) > 1 else set()
    free = [n for n in T if reach(n) and packs(n) and not any(stone(x) for x in line(n, set()))]
    o = order(free, set(have)); c = {}
    for n in o:
        for p in packs(n) or []: c[p] = c.get(p, 0) + T[n]["unit"]["count"]
        print(n, "#", cost(n), T[n]["unit"]["count"] if packs(n) else "")
    print("# in all", len(o), c, file=sys.stderr)
