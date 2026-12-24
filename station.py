"""station.py: the first space station, over Vulcanus. Its hub's middle is the cell corner 0,0 (hub cells -4..3).
North, two collectors bring oxide chunks into the hold and a crusher makes ice of them; west, one brings metallic chunks, a second
crusher makes iron ore, a furnace plates. An assembler makes white packs of ice, iron and carbon; only the carbon rides up from the ground.
Medium asteroids come even to a station that stands still: five guns, their rounds pressed aboard. Hands on one red wire
to the hub keep the hold from filling. `python challenge/station.py` writes out/station.fkp"""
from b import *
from collections import Counter
space = Site()
for x in range(-4, 4):
    for y in range(-4, 4): space.cells[(x, y)] = "the hub"
s = space.layer("station")
RED = []
def hand(x, y, d, item=None, n=None, only=None):
    k = {}
    if item: k.update(circuit_enabled="true", circuit_condition=J({"comparator": "<", "constant": n, "first_signal": {"name": item, "type": "item"}}))
    if only: k.update(filters([only] if isinstance(only, str) else only))      # every hand that takes from the hold names what it takes: one whose machine is shot away throws the hold overboard
    key = s.add("inserter", x, y, d, **k)
    if item: RED.append((key, x, y))
OX, ME = ({"chunk-filter": J([f"{k}-asteroid-chunk"])} for k in ("oxide", "metallic"))
hand(-4, 4, "N", "firearm-magazine", 60, "iron-plate")                                   # first: the plan ties this one to the hub
for x in (-3, 1): s.add("asteroid-collector", x, -7, "N", **OX); hand(x, -5, "N", "oxide-asteroid-chunk", 8)
s.add("asteroid-collector", -7, -1, "W", **ME); hand(-5, -1, "W", "metallic-asteroid-chunk", 8)
s.add("crusher", 6, -2, "N", recipe="oxide-asteroid-crushing"); hand(4, -3, "W", "ice", 300, "oxide-asteroid-chunk"); hand(4, -1, "E")
s.add("crusher", 1, 6, "N", recipe="metallic-asteroid-crushing"); hand(0, 4, "N", "iron-ore", 200, "metallic-asteroid-chunk"); hand(1, 4, "S")
s.add("electric-furnace", -7, 2); hand(-5, 1, "E", "iron-plate", 1500, "iron-ore"); hand(-5, 3, "W")
s.add("assembling-machine-2", 6, 2, recipe="space-science-pack"); hand(4, 1, "W", only=["ice", "iron-plate", "carbon"]); hand(4, 3, "E", "space-science-pack", 3000)
s.add("assembling-machine-2", -3, 6, recipe="firearm-magazine"); hand(-2, 4, "S")
for hx, hy, d, tx, ty in ((3, -5, "S", 4, -6), (-5, -4, "E", -6, -4), (-5, 6, "E", -6, 6), (4, -4, "W", 6, -4), (2, 4, "N", 3, 6)):
    hand(hx, hy, d, only="firearm-magazine"); s.add("gun-turret", tx, ty)
for x, y in [(5, 6)] + [(x, y) for y in (9, 13, 17) for x in (-1, 2, 5)]: s.add("solar-panel", x, y)
for x, y in ((-1, -5), (2, -5), (-5, -2), (-5, 2), (-1, 4), (4, 0), (2, 7), (2, 11), (2, 15)): s.pole(x, y)
s.write()
# the red wire: every counted hand, each to the nearest one before it
f = open(os.path.join(OUT, "station.fkp"), "a")
on, off = RED[:1], RED[1:]
while off:
    d, a, b = min((math.dist(a[1:], b[1:]), a, b) for a in on for b in off); assert d <= 9
    f.write(f"w {len(on)} red {a[0]} {b[0]}\n"); on.append(b); off.remove(b)
f.close()
# stage one alone: the guns, their press, poles and panels near the hub. It goes up first: what stands before the guns are loaded is lost
G = [r for r in s.rows if any(k in r for k in ("gun-turret", "firearm-magazine", "solar-panel 5,6", "solar-panel -1,9", "solar-panel 2,9", "solar-panel 5,9", "medium-electric-pole")) and "2,15" not in r and "2,11" not in r]
at = {tuple(map(int, r.split()[3].split(","))): r for r in s.rows}
G += [at[c] for c in ((-2, 4), (3, -5), (-5, -4), (-5, 6), (4, -4), (2, 4))]
G = list(dict.fromkeys(G)); keys = {r.split()[1] for r in G}
W = [l for l in open(os.path.join(OUT, "station.fkp")) if l.startswith("w ") and l.split()[3] in keys and l.split()[4] in keys]
open(os.path.join(OUT, "guns.fkp"), "w").write("fkp 3 guns\n" + "\n".join(G) + "\n" + "".join(W))
print("guns first:", Counter(r.split()[2] for r in G))
F = {(x, y) for x, y in space.cells if not (-5 <= x <= 4 and -5 <= y <= 4)}
print("foundation beyond the starter floor:", len(F))
print(Counter(r.split()[2] for r in s.rows))
# the floor: solid. A hub never lays a tile that would close a ring round empty space (found on the bench: the same cells stayed ghosts
# for ever), so every hole is floor too. Written as two Lua files, one for each stage; a cell that has a tile or a ghost is left alone
def solid(cells):
    cells = set(cells)
    while True:
        new = set()
        for y in {c[1] for c in cells}:
            xs = [c[0] for c in cells if c[1] == y]; new |= {(x, y) for x in range(min(xs), max(xs) + 1)}
        for x in {c[0] for c in cells}:
            ys = [c[1] for c in cells if c[0] == x]; new |= {(x, y) for y in range(min(ys), max(ys) + 1)}
        if new <= cells: return cells
        cells |= new
def cells_of(rows):
    t = Site().layer("t")
    for r in rows: w = r.split(); t.add(w[2], *map(int, w[3].split(",")), *( [w[4]] if len(w) > 4 and w[4] in "NESW" else []))
    return set(t.site.cells)
start = {(x, y) for x in range(-5, 5) for y in range(-5, 5)}
def floor(name, fl):
    open(os.path.join(OUT, name + "_floor.lua"), "w").write(f"-- the solid floor of {name} (written by station.py). ARGS name=PLATFORM\n" + "local C = {" + ",".join(f"{{{x},{y}}}" for x, y in fl) + """}
for _, p in pairs(game.forces.player.platforms) do if p.name == ARGS.kv.name and p.surface then local s, n = p.surface, 0
  for _, c in ipairs(C) do if s.get_tile(c[1], c[2]).name ~= 'space-platform-foundation' and s.count_entities_filtered{type = 'tile-ghost', position = {c[1] + .5, c[2] + .5}} == 0 then
    s.create_entity{name = 'tile-ghost', inner_name = 'space-platform-foundation', position = c, force = 'player'} n = n + 1 end end rcon.print('floor ghosts ' .. n) end end
""")
    print(name, "floor beyond the starter's:", len(fl) - 100)
for name, rows in (("guns", G), ("station", s.rows)): floor(name, sorted(solid(start | cells_of(rows)), key=lambda c: (max(abs(c[0]), abs(c[1])), c)))
