import sys; sys.path.insert(0, __file__.rsplit("/", 2)[0])
from run import *
n, x0, y0, x1, y1 = sys.argv[1], *map(int, sys.argv[2:6]); r = Run(sys.argv[6] if len(sys.argv) > 6 else ".game/scout", log=False)
c = r.js(f"local o={{}} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{name='{n}',area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do o[#o+1]={{math.floor(e.position.x),math.floor(e.position.y),e.amount}} end return o")
g = {(a, b): v for a, b, v in c}; print("x from", x0)
for y in range(y0, y1, 1): print("%5d " % y + "".join("." if (x, y) not in g else str(min(9, g[x, y] // 700)) for x in range(x0, x1)))
