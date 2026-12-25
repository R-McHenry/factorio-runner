"""island.py [CUT]: keeps the wells and the two steam plants on a grid of their own (its power: eight panels and a share of the turbines and engines that touch both grids), so that a base short of
power can always start again. Any paste of poles nearby joins them once more: run this after. Cuts every copper wire between the island's poles and others, and ties the base's side together"""
import subprocess, sys
S = "--sim --folder .game/main".split()
ISLAND = {(102, -39), (114, -51), (63, -56), (60, -52), (104, -51), (64, -50), (99, -48), (110, -48), (59, -45), (64, -46), (107, -46), (97, -44), (107, -41), (110, -41), (70, -40), (77, -40), (90, -40), (97, -40), (83, -37), (85, -37), (92, -36), (83, -31), (66, -51), (67, -57), (67, -60), (70, -66), (116, -45), (102, -36)}
BASE = [((43, -57), (50, -57)), ((70, -60), (77, -61)), ((73, -68), (77, -71)), ((73, -68), (70, -60)), ((57, -57), (62, -60)), ((62, -60), (70, -60)), ((70, -60), (77, -61)), ((64, -50), (66, -51)), ((66, -51), (67, -57)), ((67, -57), (67, -60)), ((67, -60), (70, -66))]
LUA = """local s=game.surfaces.vulcanus for _,e in pairs(s.find_entities_filtered{type='electric-pole',area={{40,-80},{118,-15}}}) do for _,c in pairs(e.get_wire_connector(5,true).connections) do local o=c.target.owner if o.type=='electric-pole' then rcon.print(math.floor(e.position.x)..' '..math.floor(e.position.y)..' '..math.floor(o.position.x)..' '..math.floor(o.position.y)..' '..e.name..' '..o.name) end end end"""
open("/tmp/isl.lua", "w").write(LUA)
def fk(*a): return subprocess.run(["python", "-m", "fk", *a, *S], capture_output=True, text=True).stdout
W = set()
for l in fk("game", "--file", "/tmp/isl.lua").split("\n"):
    f = l.split()
    if len(f) == 6: a, b = (int(f[0]), int(f[1]), f[4]), (int(f[2]), int(f[3]), f[5]); W.add((min(a, b), max(a, b)))
have = {(a[:2], b[:2]) for a, b in W} | {(b[:2], a[:2]) for a, b in W}
for a, b in BASE:
    if (a, b) not in have: fk("wire", "@%d,%d" % a, "medium-electric-pole", "@%d,%d" % b, "medium-electric-pole", "copper"); print("tied", a, b)
for a, b in W:
    if (a[:2] in ISLAND) != (b[:2] in ISLAND): fk("cut", "@%d,%d" % a[:2], a[2], "@%d,%d" % b[:2], b[2], "copper"); print("cut", a[:2], b[:2])
