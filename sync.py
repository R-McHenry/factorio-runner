"""Brings the ship to a stage drawing: orders out what stands otherwise (another piece, turned another way, or not in the drawing), then build.sh orders what is missing.
python challenge/sync.py FOLDER STAGE [dry]"""
import subprocess, sys
fo, st = sys.argv[1:3]; D = ".game/" + fo
def lua(t):
    open(f"/tmp/y_{fo}.lua", "w").write(t); return subprocess.run(["python", "-m", "fk", "game", "--sim", "--folder", D, "--file", f"/tmp/y_{fo}.lua"], capture_output=True, text=True).stdout
DIR = {"N": 0, "E": 4, "S": 8, "W": 12}
want = {}
for l in open(f"challenge/out/{st}.fkp"):
    p = l.split()
    if p[0] == "e": want[tuple(map(int, p[3].split(",")))] = (p[2], DIR.get(p[4], 0) if len(p) > 4 else 0)
o = lua("""local s=game.surfaces["platform-1"] local t={} for _,e in pairs(s.find_entities_filtered{force="player"}) do if e.type~="entity-ghost" and e.type~="tile-ghost" and e.name~="space-platform-hub" then t[#t+1]=e.name..","..math.floor(e.position.x)..","..math.floor(e.position.y)..","..e.direction end end rcon.print(table.concat(t," "))""")
FREE = ("gun-turret", "solar-panel", "lab", "cargo-bay", "medium-electric-pole", "crusher", "electric-furnace", "constant-combinator", "pipe", "assembling-machine-2", "asteroid-collector")
FAM = [("inserter", "fast-inserter", "bulk-inserter"), ("assembling-machine-1", "assembling-machine-2", "assembling-machine-3"), ("transport-belt", "fast-transport-belt"), ("underground-belt", "fast-underground-belt")]
fam = lambda n: next((f for f in FAM if n in f), n)
out = []
for w in o.split():
    n, x, y, d = w.split(","); k = int(x), int(y); g = want.get(k)
    if not g or fam(g[0]) != fam(n) or (g[1] != int(d) and n not in FREE and not n.endswith("combinator")): out.append((n, *k, d, g))
print(len(out), "to take out:", out[:12])
if out and "dry" not in sys.argv:
    print(lua("""local s=game.surfaces["platform-1"] local n=0 for a,x,y in ("%s"):gmatch("(%%S+),(%%-?%%d+),(%%-?%%d+)") do for _,e in pairs(s.find_entities_filtered{name=a,area={{x+.0,y+.0},{x+1,y+1}}}) do if math.floor(e.position.x)==tonumber(x) and math.floor(e.position.y)==tonumber(y) then if e.order_deconstruction("player") then n=n+1 end end end end rcon.print("ordered out "..n)""" % " ".join(f"{n},{x},{y}" for n, x, y, *_ in out)))
    subprocess.run(["python", "-m", "fk", "sim", "run", "1m", "--folder", D], capture_output=True)
    print(subprocess.run(["challenge/build.sh", fo, st, "1s"], capture_output=True, text=True).stdout)
