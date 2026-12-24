"""origin.py FOLDER: the tile for the first tissue cell from which all four ores are reached in the fewest steps"""
import sys
from g import G
from tissue import SITES
g = G(sys.argv[1], fresh=True); A = {}
g.lua('local S=game.surfaces.nauvis S.request_to_generate_chunks({0,30},8) S.force_generate_chunk_requests() rcon.print(1)')
for n in ("iron-ore", "copper-ore", "coal", "stone"):
    t = g.lua(f"local o={{}} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{name='{n}',area={{{{-260,-230}},{{260,290}}}}}}) do o[#o+1]=math.floor(e.position.x)..','..math.floor(e.position.y)..','..e.amount end rcon.print(table.concat(o,' '))")
    for q in t.split():
        x, y, a = map(int, q.split(",")); A[n, x, y] = a
cache = {}
def site(n, x, y):
    k = n, x, y
    if k not in cache:
        cache[k] = sum(A.get((n, x + i, y + j), 0) for i in range(7) for j in range(9))
    return cache[k]
best = []
for x0 in range(-44, 4):
    for y0 in range(20, 68):
        d = {}
        for a in range(-2, 3):
            for b in range(-2, 3):
                for x, y, _ in SITES.values():
                    for n in ("iron-ore", "copper-ore", "coal", "stone"):
                        if site(n, x0 + 48 * a + x, y0 + 48 * b + y) >= 4000:
                            d[n] = min(d.get(n, 9), abs(a) + abs(b))
        best.append((2 * d.get("iron-ore", 9) + d.get("copper-ore", 9) + d.get("coal", 9) + d.get("stone", 9), x0, y0, d))
best.sort(key=lambda t: t[:3])
print(len(A), "ore tiles;", *best[:6], sep="\n")
