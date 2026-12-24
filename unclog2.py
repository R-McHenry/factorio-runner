"""unclog.py ITEM X0 Y0 X1 Y1: a belt lane stuck with a stray item: its tiles with the item are ordered out (robots carry items and belts away) and laid again."""
import sys, subprocess, re, time, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/.."); sys.path.insert(0, "challenge")
F = [".game/main"]
def lua(f, *a): return subprocess.run([sys.executable, "-m", "fk", "game", "--file", f"challenge/lua/{f}.lua", "--sim", "--folder", F[0], *map(str, a)], capture_output=True, text=True).stdout
from draw17 import *
item, *box = sys.argv[1:]
open(H + "/lua/stuck.lua", "w").write('''-- stuck.lua ITEM X0 Y0 X1 Y1: tiles of belt with the item, as x,y
local w=ARGS.words local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{area={{tonumber(w[2]),tonumber(w[3])},{tonumber(w[4]),tonumber(w[5])}},type={"transport-belt","underground-belt","splitter"}}) do local n=0 for i=1,e.get_max_transport_line_index() do n=n+e.get_transport_line(i).get_item_count(w[1]) end if n>0 then e.order_deconstruction("player") o[#o+1]=e.position.x..","..e.position.y end end rcon.print("AT "..table.concat(o," "))''')
at = lua("stuck", item, *box); print(at)
import math as m
cells = [(m.floor(float(a)), m.floor(float(b))) for a, b in re.findall(r"(-?[\d.]+),(-?[\d.]+)", at)]
l = W.layer("unclog2"); 
for lay in list(W.layers.values()):
    for k, (n, x, y, d, a) in lay.e.items():
        if lay.name != "unclog2" and "belt" in n + ("belt" if n.endswith("splitter") else "") and W.occ.get((x, y), [0] * 5)[4] == lay.name and any(c in cells for c in foot(n, x, y, d)): l.e[k] = (n, x, y, d, a)
l.write(); print(len(cells), "tiles,", len(l.e), "laid again")
time.sleep(float(os.environ.get("WAIT", 12)))
print(subprocess.run([sys.executable, "-m", "fk", "paste", "--sim", "--folder", F[0], "challenge/layouts/unclog2.fkp", "@0,0", "ghosts"], capture_output=True, text=True).stdout)
