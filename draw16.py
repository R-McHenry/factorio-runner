"""draw16.py: 36 MW of steam on home's coal, for the day the fuel cells run out (about 14h50): twenty boilers, forty engines, one coal belt between."""
from draw15 import *
sh_ = W.layer("steamshop")
bench(sh_, 139, 131, "steam-engine", 40, dict(iron_gear_wheel=48, iron_plate=60, pipe=30), bar=5)
bench(sh_, 135, 131, "boiler", 20, dict(stone_furnace=6, pipe=24), bar=2)
sh_.cover(MP); sh_.write()
sp = W.layer("steam"); B = 92; COL = [19, 22, 26, 29, 33, 36, 40, 43, 47, 50]; GAP = [24, 31, 38, 45]
for x in COL:
    sp.put("fast-inserter", x, B - 1, "S"); sp.put("boiler", x, B - 2, "N"); sp.put("steam-engine", x, B - 6, "N"); sp.put("steam-engine", x, B - 11, "N")
    sp.put("fast-inserter", x, B + 1, "N"); sp.put("boiler", x, B + 2, "S"); sp.put("steam-engine", x, B + 6, "N"); sp.put("steam-engine", x, B + 11, "N")
for g in GAP:
    for y in (B - 2, B + 2): sp.put("pipe", g, y)
    for y in (B - 8, B - 1, B + 1, B + 8): sp.put(MP, g, y)
for x, y in ((17, B - 2), (16, B - 2), (16, B - 1), (16, B), (16, B + 1), (16, B + 2), (17, B + 2)): sp.put("pipe", x, y)
for y in (B - 8, B - 1, B + 1, B + 8): sp.put(MP, 17 if abs(y - B) > 1 else 17, y); sp.put(MP, 52, y)
sp.path([(53, B), (18, B)])
sp.cover(MP); sp.write()
pp = W.layer("steamport"); pp.put("roboport", 57, 100); pp.put("roboport", 60, 138); pp.cover(MP); pp.write()
sf = W.layer("steamfeed")
swap(sf, "splitter", 62, 54, "N"); wander(sf, (62, 53), (54, B), last="W", box=(36, 50, 100, 110)); sf.write()
sw = W.layer("steamwater"); pipes(sw, [(168, 146), (168, 162), (16, 162), (16, B + 3)]); sw.write()
en_ = Layer(W, "engines")               # three mall cells that have done their work make engines and boilers: the mall's belts bring plates and gears, robots only the pipes
for x in (118, 122):
    en_.put("assembling-machine-1", x, 5, recipe="steam-engine", force=True); en_.put("inserter", x, 3, "S", force=True, **below("steam-engine", 40)); en_.put("requester-chest", x + 1, 2, force=True, **want(pipe=30))
en_.put("assembling-machine-1", 110, -1, recipe="boiler", force=True); en_.put("inserter", 110, 1, "N", force=True, **below("boiler", 20)); en_.put("requester-chest", 111, 2, force=True, **want(pipe=24, stone_furnace=6))
en_.write()
z5 = W.layer("lasers5"); guns_at(z5, [(-34, 28, 4), (-46, 46, 3), (-66, 20, 3), (-116, 90, 2), (-166, 90, 2), (-216, 90, 2), (-266, 90, 2), (-316, 90, 2), (-360, 90, 2)]); z5.cover(MP); z5.write()
cm = W.layer("cumerge"); swap(cm, "splitter", 152, 26, "E"); cm.write()      # the second copper belt meets the first BEFORE gc2's tap at 160 as well: gc2 stood dry while the array behind it was full
fx = Layer(W, "steelfix")               # home's arrays go over to steel furnaces: twice the plates for the same coal (lua/upgrade.lua -25,24,25,56 stone-furnace steel-furnace)
for l in ("copper1", "copper2", "iron1", "iron2"):
    for k, (n, x, y, d, a) in W.layers[l].e.items():
        if n == "stone-furnace": fx.put("steel-furnace", x, y, d, force=True)
fx.write()
fr = W.layer("frames")                  # robot frames were what yellow packs waited for: four more makers, robot-fed, next to the port at 94,95
for x, y in ((73, 98), (77, 98), (73, 106), (77, 106)): bench(fr, x, y, "flying-robot-frame", 60, dict(electric_engine_unit=8, battery=16, steel_plate=8, electronic_circuit=24), bar=3)
fr.cover(MP); fr.write()
rl_ = W.layer("rails")                  # one long hand took 50 rails a minute off their maker, a pack in five seconds needs 200: the rest goes by robot
for x in (204, 206): rl_.put("fast-inserter", x, 34, "N", **below("rail", 600)); rl_.put("passive-provider-chest", x, 35)
rl_.cover(MP); rl_.write()
sq = W.layer("sunport"); sq.put("roboport", 97, 300); sq.put("substation", 101, 297); sq.wires += [((101, 297), (111, 295))]; sq.write()
sk = W.layer("sunlink")                 # the first tile hung on a medium pole 9.5 away: 24 MW of sun fed nothing for two hours
sk.put("substation", 157, 208); sk.wires += [((157, 208), (147, 205)), ((157, 208), (165, 207))]; sk.write()
z6 = W.layer("lasers6"); guns_at(z6, [(-426, 212, 6), (-424, 236, 3), (296, -36, 8), (322, -56, 4), (192, -68, 4), (226, -76, 3), (-90, 108, 4)]); z6.cover(MP); z6.write()
fc = Layer(W, "fastcells")              # later the same two cells make fast belts
for x in (118, 122):
    fc.put("assembling-machine-1", x, 5, recipe="fast-transport-belt", force=True); fc.put("inserter", x, 3, "S", force=True, **below("fast-transport-belt", 100)); fc.put("requester-chest", x + 1, 2, force=True, **want(transport_belt=60))
fc.write()
s2 = W.layer("steamfeed2")              # the northern coal row stood while a dozen boilers were cold: half of it round the patch into the boilers' belt
swap(s2, "splitter", 34, 50, "W"); wander(s2, (33, 51), (62, 64), last="E", box=(20, 46, 70, 78)); s2.write()
cn = W.layer("coalnorth")               # a third row on home's coal, its northern edge
n, a, b, g, u = 0, 99, 0, [], []
for x in (37, 40, 43, 48, 51, 54, 57):
    if richness("coal", x, 43) >= 1500 and all(q not in W.occ for q in foot("electric-mining-drill", x, 43)): cn.put("electric-mining-drill", x, 43, "S"); n += 1; u.append(x)
print("coal north", n, u)
# more sun, west of the field: hung on the substations beside it
k = 24
for r in (3, 4, 5, 6):
    for c in range(3):
        x0, y0 = 84 - 18 * c, 196 + 18 * r
        cells = [(x, y) for x in range(x0, x0 + 18) for y in range(y0, y0 + 18)]
        if any(q in HARD for q in cells) or sum(q in W.occ for q in cells) > 0:
            print("sun tile", x0, y0, "not free", [W.occ.get(q, 'hard')[0] for q in cells if q in HARD or q in W.occ][:3]); continue
        l = W.layer(f"sun{k}"); suntile(l, x0, y0); l.write(); k += 1
print("sun tiles to", k - 1)
