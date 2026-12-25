"""draw.py FOLDER TITLE [SURFACE]: what stands in a running game, drawn from above -> out/map_FOLDER.svg (nothing is planned here, only read)"""
import os, sys
from g import G
folder, title = sys.argv[1], sys.argv[2]
g = G(folder)
KIND = [("mines", "#257de0", ("mining-drill",)), ("furnaces", "#f47230", ("furnace",)), ("assemblers, plants", "#00b894", ("assembling-machine",)),
        ("labs", "#191919", ("lab",)), ("roboports", "#666666", ("roboport",)), ("belts, chests, poles, brains", "#b4b4b4", None)]
if folder.startswith(("seek", "outp")):
    KIND = KIND[:folder.startswith("outp")] + [("the belt", "#f47230", ("transport-belt",))] + KIND[4:5] + [("chests, poles, brains", "#b4b4b4", None)]
ask = """local S=game.surfaces.nauvis local o={} for _,e in pairs(S.find_entities_filtered{force='player'}) do local t=e.type if t~='entity-ghost' and t~='construction-robot' and t~='logistic-robot' and t~='character' and t~='spider-vehicle' and t~='spider-leg' then
  local b=e.selection_box o[#o+1]=t..','..math.floor(b.left_top.x+.5)..','..math.floor(b.left_top.y+.5)..','..math.max(1,math.floor(b.right_bottom.x-b.left_top.x+.5))..','..math.max(1,math.floor(b.right_bottom.y-b.left_top.y+.5)) end end _G.O=o rcon.print(#o)"""
n = int(g.lua(ask))
things = []
for i in range(0, n, 2000):
    things += [(t, *map(int, r)) for t, *r in (q.split(",") for q in g.lua(f"rcon.print(table.concat(_G.O,';',{i+1},{min(n, i+2000)}))").split(";"))]
x0, y0 = min(t[1] for t in things) - 12, min(t[2] for t in things) - 12
x1, y1 = max(t[1] for t in things) + 16, max(t[2] for t in things) + 16
def ground(what, step=2):
    m = int(g.lua(f"local S=game.surfaces.nauvis local o={{}} for y={y0},{y1},{step} do for x={x0},{x1},{step} do if {what} then o[#o+1]=x..','..y end end end _G.O=o rcon.print(#o)"))
    out = []
    for i in range(0, m, 3000):
        out += [tuple(map(int, q.split(","))) for q in g.lua(f"rcon.print(table.concat(_G.O,';',{i+1},{min(m, i+3000)}))").split(";")]
    return out
water = ground("S.get_tile(x,y).collides_with('water_tile')")
ore = ground(f"S.count_entities_filtered{{type='resource',area={{{{x,y}},{{x+2,y+2}}}}}}>0")
k = min(4, 1100 / (x1 - x0))
w, h = max(700, (x1 - x0) * k), (y1 - y0) * k + 74
R = lambda x, y, a, b, c: f'<rect x="{(x-x0)*k:.1f}" y="{(y-y0)*k+70:.1f}" width="{a*k:.1f}" height="{b*k:.1f}" fill="{c}"/>'
s = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" width="{w:.0f}" height="{h:.0f}" font-family="system-ui, sans-serif"><rect width="100%" height="100%" fill="#ffffff"/>',
     f'<text x="14" y="26" font-size="16" font-weight="600" fill="#191919">{title}</text>']
x = 14
for name, col, _ in KIND + [("ore", "#e8dcc4", 0), ("water", "#d9e6ee", 0)]:
    s.append(f'<rect x="{x}" y="42" width="11" height="11" fill="{col}"/><text x="{x+16}" y="52" font-size="12" fill="#666666">{name}</text>')
    x += 32 + 6.6 * len(name)
s += [R(x, y, 2, 2, "#d9e6ee") for x, y in water] + [R(x, y, 2, 2, "#e8dcc4") for x, y in ore]
for name, col, types in reversed(KIND):
    known = {t for _, _, ts in KIND if ts for t in ts}
    s += [R(x, y, a, b, col) for t, x, y, a, b in things if (t in types if types else t not in known)]
f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "out", f"map_{folder}.svg")
open(f, "w").write("".join(s) + "</svg>")
print(f, n, "things", int(w), int(h), os.path.getsize(f) // 1000, "kB")
