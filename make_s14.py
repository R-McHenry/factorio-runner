"""s14: Ember, the station over Fulgora: space science. Iron plates and ice come up by rocket (the scrap gives both), only the carbon is caught:
four collectors take carbonic chunks, one crusher, three makers, eleven panels, four gun turrets against the middling asteroids that drift there."""
import json, lib
from lib import *
keep = dict(lib.POLES); lib.POLES.clear()
L = Lay("ember")
P, C = "space-science-pack", "carbonic-asteroid-chunk"
post = "P_-2_-5"; wired = []
def hand(x, y, frm, sig=None, n=0, **at):
    k = L.ins(x, y, frm, **({**at, **when(sig, n)} if sig else at))
    if sig: wired.append(k)
L.add("crusher", 0, -7, recipe="carbonic-asteroid-crushing"); hand(-1, -5, "S", "carbon", 400, only=C); hand(0, -5, "N")
for x, y, hx, d in ((6, -3, 4, "E"), (6, 2, 4, "E"), (-7, -3, -5, "W"), (-7, 2, -5, "W")):
    L.tl("asteroid-collector", x - 1, y - 1, d, **{"chunk-filter": json.dumps([C])}); hand(hx, y, d, C, 5, only=C)
for x in (-3, 0, 3): L.add(A2, x, 6, recipe=P); hand(x - 1, 4, "N", P, 2000); hand(x, 4, "S")
for x, y, hx, hy, d in ((-4, -7, -3, -5, "S"), (3, -7, 3, -5, "S"), (5, -1, 4, -1, "W"), (-7, -1, -5, 0, "E")):
    L.tl("gun-turret", x, y); hand(hx, hy, d, only="firearm-magazine")
for x in (-9, -6, 6, 9): L.add("solar-panel", x, 6)
for x in (-9, -6, -3, 0, 3, 6, 9): L.add("solar-panel", x, 10)
L.pole((-2, -5), (1, -5), (-5, -5), (4, -5), (-5, -1), (4, 0), (-5, 4), (-2, 4), (1, 4), (4, 4), (0, 8), (-7, 8), (7, 8))
# the hands hang on one red wire among themselves; the plan joins one of them to the hub
at = {k: (x, y) for k, n, x, y, *_ in L.ents}; inn, L.red = [wired[0]], []
while len(inn) < len(wired):
    d, a, b = min((((at[a][0] - at[b][0]) ** 2 + (at[a][1] - at[b][1]) ** 2) ** .5, a, b) for a in inn for b in wired if b not in inn)
    if d > 8.5: print("!! ember: a wire of", d)
    L.red.append((a, b)); inn.append(b)
GUN = [("gun-turret",), ("solar-panel", 6, 6), ("solar-panel", -6, 6)]
L.write()
# the guns' stage: what stands first, with its floor
def first(e):
    k, n, x, y, *_ = e
    return n == "gun-turret" or n == POLE or (n == "solar-panel" and (x, y) in ((6, 6), (-6, 6), (-9, 6), (9, 6))) or (n == INS and (x, y) in ((-3, -5), (3, -5), (4, -1), (-5, 0)))
whole_ents = L.ents; L.ents = [e for e in whole_ents if first(e)]; used1 = set()
for e in L.ents: used1 |= set(L.cells(e[1], e[2], e[3], e[4]))
G = {k for k, *_ in L.ents}; L.name = "ember_guns"; L.red = []; L.wires = []; L.write(); L.name = "ember"; L.ents = whole_ents
json.dump(dict(lib.POLES), open(os.path.join(OUT, "ember_poles.json"), "w")); lib.POLES.clear(); lib.POLES.update(keep); json.dump(keep, open(lib.REG, "w"))
floor = set(L.used); hub = {(x, y) for x in range(-4, 4) for y in range(-4, 4)}; pack = {(x, y) for x in range(-5, 5) for y in range(-5, 5)}
if hub & floor: print("!! on the hub", hub & floor)
whole = floor | pack
# holes: empty cells the outside does not reach are floored too
out, st = set(), [(-20, -20)]
while st:
    c = st.pop()
    if c in out or c in whole or max(map(abs, c)) > 20: continue
    out.add(c); st += [(c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)]
whole = {(x, y) for x in range(-20, 21) for y in range(-20, 21)} - out
# the poles at y 8 hang on floor beside the makers: a way of floor from the hub to each
used1 |= {(x, 5) for x in range(-5, 5)} | {(x, y) for x in (0,) for y in range(5, 9)} | {(x, y) for x in (-7, 7) for y in range(7, 9)}
need = sorted(whole - pack); print("ember: floor", len(need), "of its own;", len(used1 - pack), "for the guns")
for nm, cells in (("ember_floor", need), ("ember_floor1", sorted(used1 - pack))): open(os.path.join(HERE, "lua", nm + ".lua"), "w").write("-- the floor of Ember as foundation ghosts, before its paste (written by make_s14.py): ARGS surface=platform-N\nlocal s, n = game.surfaces[ARGS.kv.surface], 0\nfor _, c in ipairs{" + ",".join("{%d,%d}" % c for c in cells) + "} do if s.get_tile(c[1], c[2]).name == 'empty-space' then s.create_entity{name='tile-ghost', inner_name='space-platform-foundation', position={c[1]+0.5, c[2]+0.5}, force='player'} n = n + 1 end end\nrcon.print(n .. ' floor ghosts')\n")
